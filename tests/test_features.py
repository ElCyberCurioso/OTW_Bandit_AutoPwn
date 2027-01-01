"""Unit tests for the Phase 3 backend features (F1-F5).

These avoid the heavy optional deps (pandas/paramiko) that conftest stubs, by
monkeypatching at the data/SSH boundary. Network is never touched.
"""
import threading

import pytest

import lib.data_utilities as data_utilities
import lib.exploitation_chain as ec


# --- F1: cooperative cancellation ---------------------------------------

def test_exploit_from_to_cancels_before_any_level(monkeypatch):
    calls = {"n": 0}

    def _boom(*a, **k):
        calls["n"] += 1
        return {"next_password": "x"}

    monkeypatch.setattr(ec, "exploit_chain", {"bandit0": _boom})
    ev = threading.Event()
    ev.set()  # cancel requested before we start

    ec.exploit_from_to("bandit0", "pw", False, "bandit5", cancel_event=ev)

    assert calls["n"] == 0  # no exploitation function ran


# --- F3: get_credentials_for_user ---------------------------------------

def test_get_credentials_for_user_ok(monkeypatch):
    monkeypatch.setattr(ec.data_utilities, "get_custom_data_json", lambda **k: "DF")
    monkeypatch.setattr(ec, "_select_credential_type", lambda df, user: ("secret123", False))
    assert ec.get_credentials_for_user("bandit5") == ("secret123", False)


def test_get_credentials_for_user_missing_raises(monkeypatch):
    monkeypatch.setattr(ec.data_utilities, "get_custom_data_json", lambda **k: "DF")
    monkeypatch.setattr(ec, "_select_credential_type", lambda df, user: ("", False))
    with pytest.raises(ValueError):
        ec.get_credentials_for_user("bandit5")


# --- F3: exploit_range --------------------------------------------------

def test_exploit_range_rejects_backwards():
    with pytest.raises(ValueError):
        ec.exploit_range("bandit5", "bandit2")


def test_exploit_range_runs_forward(monkeypatch):
    seen = {}

    monkeypatch.setattr(ec, "get_credentials_for_user", lambda u: ("pw", False))

    def _fake_exploit(start_user, secret, is_sshkey, target_user, cancel_event=None):
        seen.update(start=start_user, secret=secret, sshkey=is_sshkey, target=target_user)

    monkeypatch.setattr(ec, "exploit_from_to", _fake_exploit)
    ec.exploit_range("bandit2", "bandit5")

    assert seen == {"start": "bandit2", "secret": "pw", "sshkey": False, "target": "bandit5"}


# --- F4: verify_credentials ---------------------------------------------

class _FakeClient:
    def close(self):
        pass


def test_verify_credentials_success(monkeypatch):
    monkeypatch.setattr(ec, "get_credentials_for_user", lambda u: ("pw", False))
    monkeypatch.setattr(ec.ssh_utilities, "connect_ssh_with_retries", lambda *a, **k: _FakeClient())
    assert ec.verify_credentials("bandit5") is True


def test_verify_credentials_failure(monkeypatch):
    monkeypatch.setattr(ec, "get_credentials_for_user", lambda u: ("pw", False))

    def _boom(*a, **k):
        raise Exception("auth failed")

    monkeypatch.setattr(ec.ssh_utilities, "connect_ssh_with_retries", _boom)
    assert ec.verify_credentials("bandit5") is False


def test_verify_credentials_missing_raises(monkeypatch):
    def _missing(u):
        raise ValueError("no creds")

    monkeypatch.setattr(ec, "get_credentials_for_user", _missing)
    with pytest.raises(ValueError):
        ec.verify_credentials("bandit5")


# --- F5: get_progress_summary -------------------------------------------

def test_get_progress_summary(monkeypatch):
    sample = [
        {"user": "bandit0", "password": "bandit0", "sshkey": ""},
        {"user": "bandit1", "password": "abc", "sshkey": ""},
        {"user": "bandit2", "password": "", "sshkey": ""},
        {"user": "bandit3", "password": "", "sshkey": "KEYDATA"},
        {"user": "bandit10", "password": "", "sshkey": ""},
    ]
    monkeypatch.setattr(data_utilities.json_manage, "get_info_json", lambda *a, **k: sample)

    s = data_utilities.get_progress_summary()

    assert s["solved"] == ["bandit0", "bandit1", "bandit3"]
    assert s["pending"] == ["bandit2", "bandit10"]  # sorted by level number
    assert s["total"] == 5
    assert s["solved_count"] == 3


# --- bandit28_29 wiring (no network) ------------------------------------

def test_bandit28_29_clones_and_reads_history(monkeypatch):
    calls = {}

    monkeypatch.setattr(ec.ssh_utilities, "ssh_connection", lambda u, p: _FakeClient())
    monkeypatch.setattr(ec.remote_utilities, "get_temp_directory", lambda c, u: "/tmp/x")

    def _fake_clone(client, temp_dir, repo_url, password):
        calls["repo_url"] = repo_url
        calls["temp_dir"] = temp_dir

    monkeypatch.setattr(ec.remote_utilities, "git_clone_remote", _fake_clone)

    def _fake_run(client, command):
        calls["command"] = command
        return "THEPASSWORD29"

    monkeypatch.setattr(ec.ssh_utilities, "run", _fake_run)

    result = ec.bandit28_29("bandit28", "pw", "bandit29")

    assert result == {"next_password": "THEPASSWORD29"}
    assert calls["repo_url"].endswith("/home/bandit28-git/repo")
    assert "git log -p" in calls["command"] and "/tmp/x" in calls["command"]

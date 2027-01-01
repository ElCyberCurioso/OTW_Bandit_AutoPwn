import sys

import lib.menu as menu
import lib.utilities as utilities
import lib.exploitation_chain as ec
import lib.export_utilities as export_utilities
import lib.data_utilities as data_utilities

def handle_menu(_):
    menu.menu()

# Method that handles HACK mode
def handle_hack(args):
    utilities.validate_user(args.user)
    from_user = getattr(args, "from_user", None)
    if from_user:
        utilities.validate_user(from_user)
        ec.exploit_range(from_user, args.user)
    else:
        ec.main(args.user)

# Method that handles EDIT mode
def handle_edit(args):
    password = ""
    temp_folder = ""
    notes = ""
    sshkey = ""
    
    if args.password:
        password = args.password
    if args.temp_folder:
        temp_folder = args.temp_folder
    if args.notes:
        notes = args.notes
    if args.sshkey:
        sshkey = args.sshkey
    
    data_utilities.update_info_for_user(args.user, new_password=password, new_temp_folder=temp_folder, new_notes=notes, new_sshkey=sshkey)

# Method that handles DELETE mode
def handle_delete(args):
    fields = []
    utilities.validate_user(args.user)
    
    if args.password:
        fields.append("password")
    if args.temp_folder:
        fields.append("temp_folder")
    if args.notes:
        fields.append("notes")
    if args.sshkey:
        fields.append("sshkey")

    data_utilities.delete_info_for_user(args.user, fields)

def get_selected_fields(args):
    field_names = ["user", "password", "details", "tags", "url", "temp_folder", "notes"]
    selected_flags = [args.users, args.password, args.details, args.tags, args.url, args.temp_folder, args.notes]
    list_all = all(selected_flags) or not any(selected_flags)
    if list_all:
        return field_names
    return [name for flag, name in zip(selected_flags, field_names) if flag]

# Method that handles LIST mode
def handle_list(args):
    if args.user:
        utilities.validate_user(args.user)
        print(f"Listing data for user {args.user}\n")
    else:
        print("Listing data for all users\n")

    fields = get_selected_fields(args)
    utilities.print_table(fields, users=args.user)

# Method that handles EXPORT mode
def handle_export(args):
    print("[+] Exporting data")
    invalid_fields = []
    array_selected_fields = []

    if args.ordered_args:
        valid_fields = {"user", "password", "details", "tags", "url", "sshkey", "temp_folder", "notes"}
        selected_fields = args.ordered_args[0][1]
        array_selected_fields = selected_fields.split(',')
        invalid_fields = [field for field in array_selected_fields if field not in valid_fields]
        if invalid_fields:
            print(f"[!] Invalid fields: {invalid_fields}")
            sys.exit(1)
        print(f"​\n[+] Exporting fields: {selected_fields}")

    users = []
    if args.user:
        utilities.validate_user(args.user)
        users = args.user

    # Each format flag carries its own output filename; export whichever are set.
    exports = [
        (args.pdf, {"is_pdf": True}),
        (args.excel, {"is_excel": True}),
        (getattr(args, "json", None), {"is_json": True}),
        (getattr(args, "csv", None), {"is_csv": True}),
        (getattr(args, "markdown", None), {"is_markdown": True}),
    ]

    for filename, kwargs in exports:
        if filename:
            export_utilities.export(array_selected_fields, filename, users, **kwargs)

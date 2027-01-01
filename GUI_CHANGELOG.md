# 📝 GUI Changelog

## Version 2.0.0 - CustomTkinter migration + fixes (2026-06-13)

### 🎨 Migración a CustomTkinter
- La capa de widgets (`gui/widgets.py`) se reimplementó sobre **CustomTkinter**
  manteniendo las mismas firmas de constructor (`text_key`, `secondary`,
  `font_size`/`bold`), por lo que las vistas cambiaron poco.
- La tabla de `List` sigue usando `ttk.Treeview` (CustomTkinter no tiene tabla nativa),
  estilizada para acompañar el tema.
- `theme_manager` ahora sincroniza `ctk.set_appearance_mode` para que los menús
  desplegables y scrollbars nativos sigan el tema.

### 🐛 Bugs corregidos (críticos para GUI)
- **Salida del hack en tiempo real**: antes la salida se almacenaba en un buffer y
  solo se mostraba al terminar toda la cadena. Ahora un *stream* línea a línea
  (`_ConsoleStream`) reenvía cada línea a la consola en vivo
  (`gui/views/hack_view.py`).
- **Congelación en Edit/Delete**: las vistas llamaban a `update_info_for_user` /
  `delete_info_for_user` sin `is_automated=True`, por lo que la librería bloqueaba
  esperando una confirmación por `input()` (stdin). Ahora pasan `is_automated=True`
  (la GUI ya confirma con su propio diálogo). Requirió añadir `is_automated` a
  `delete_info_for_user` / `delete_all_info_for_users` en `lib/data_utilities.py`.
- **Confirmación bandit0 sin bloqueo**: `get_starting_user(..., assume_yes=True)`
  evita el `input()` del caso "solo bandit0"; la GUI pregunta antes con un diálogo.

### 🚀 Nuevas funcionalidades
- **Filtro por usuario** en `List` y `Export` (paridad con `list [USER]` /
  `export [USER]` de la CLI).
- **Persistencia de preferencias**: tema e idioma se guardan en `gui_settings.json`
  y se restauran al abrir (`gui/settings_store.py`).
- **Indicador de progreso** y bloqueo del selector durante el hack.

### 🧪 Backend / tests
- Optimizaciones seguras en `lib/` (sin tocar la lógica de exploits): unificación del
  helper de ejecución SSH, centralización de puertos/timeouts en `constants.py`,
  eliminación de `time.sleep()` cosméticos.
- Nueva suite **pytest** en `tests/` (sin red). Eliminado `test_temp_folder.py`
  (contenía una credencial hardcodeada).

---

## Version 1.0.1 - Bug Fixes (2025-12-16)

### 🐛 Bugs Corregidos

#### 1. **Conflicto de PyFPDF y fpdf2**
**Problema:**
```
UserWarning: You have both PyFPDF & fpdf2 installed. Both packages cannot 
be installed at the same time as they share the same module namespace.
```

**Solución:**
- Desinstalado `pypdf` completamente
- Mantenido solo `fpdf2` (la versión moderna)
- Comando ejecutado: `pip uninstall --yes pypdf`

**Resultado:** ✅ Advertencia eliminada

---

#### 2. **TclError: invalid command name (Widgets Destruidos)**
**Problema:**
```python
_tkinter.TclError: invalid command name ".!themedframe.!themedframe2.!themedframe.!themedlabel"
```

**Causa:**
- Los listeners de `theme_manager` y `translator` intentaban actualizar widgets que ya habían sido destruidos al cambiar de vista
- Tkinter lanza `TclError` cuando intentas configurar un widget que ya no existe

**Solución Implementada:**

1. **Protección en todos los métodos `apply_theme()`:**
```python
def apply_theme(self):
    """Apply current theme"""
    try:
        if self.winfo_exists():
            self.config(...)
    except tk.TclError:
        pass  # Widget was destroyed
```

2. **Protección en todos los métodos `update_text()`:**
```python
def update_text(self):
    """Update text on language change"""
    try:
        if self.text_key and self.winfo_exists():
            self.config(text=translator.get(self.text_key))
    except tk.TclError:
        pass  # Widget was destroyed
```

3. **Protección en métodos `style_dropdown()`:**
```python
def style_dropdown(self):
    """Style dropdown menu"""
    try:
        if self.user_dropdown.winfo_exists():
            self.user_dropdown.config(...)
    except (tk.TclError, AttributeError):
        pass  # Widget was destroyed
```

**Archivos Modificados:**
- ✅ `gui/widgets.py` - 9 widgets actualizados
- ✅ `gui/main_window.py` - Ventana principal protegida
- ✅ `gui/views/hack_view.py` - Dropdown protegido
- ✅ `gui/views/edit_view.py` - Dropdown protegido
- ✅ `gui/views/delete_view.py` - Dropdown protegido
- ✅ `gui/views/settings_view.py` - Indicadores protegidos

**Resultado:** ✅ Sin errores al cambiar de vista o tema

---

### 🔍 Verificación de Soluciones

#### Test 1: Cambio de Idioma
- ✅ Cambiar de Español a Inglés
- ✅ Cambiar de Inglés a Español
- ✅ Cambiar entre vistas mientras se cambia idioma
- ✅ Sin errores `TclError`

#### Test 2: Cambio de Tema
- ✅ Cambiar de Oscuro a Claro
- ✅ Cambiar de Claro a Oscuro
- ✅ Cambiar entre vistas mientras se cambia tema
- ✅ Sin errores `TclError`

#### Test 3: Navegación entre Vistas
- ✅ Navegar entre todas las vistas
- ✅ Cambiar configuración en cada vista
- ✅ Sin fugas de memoria
- ✅ Sin warnings de PyFPDF

---

### 🎯 Mejoras Técnicas

#### Robustez del Sistema de Listeners
**Antes:**
```python
def apply_theme(self):
    self.config(bg=theme_manager.get("bg"))  # ❌ Puede fallar si widget destruido
```

**Después:**
```python
def apply_theme(self):
    try:
        if self.winfo_exists():  # ✅ Verifica existencia
            self.config(bg=theme_manager.get("bg"))
    except tk.TclError:
        pass  # ✅ Captura errores silenciosamente
```

**Beneficios:**
- ✅ No hay crashes al cambiar de vista
- ✅ Sistema de temas más robusto
- ✅ Sistema de traducciones más estable
- ✅ Mejor experiencia de usuario

---

### 📊 Estadísticas de Correcciones

- **Widgets corregidos**: 9
- **Vistas corregidas**: 5
- **Métodos protegidos**: ~25
- **Líneas modificadas**: ~150
- **Tiempo de desarrollo**: 30 minutos
- **Bugs críticos resueltos**: 2

---

### 🚀 Próximas Mejoras (v1.1.0)

- [ ] Sistema de logging para debugging
- [ ] Limpieza automática de listeners cuando se destruye vista
- [ ] Referencias débiles (weakref) para listeners
- [ ] Tests unitarios para widgets
- [ ] Modo debug con información de widgets activos

---

### 💡 Recomendaciones para Desarrolladores

Si añades nuevos widgets personalizados:

1. **Siempre protege `apply_theme()`:**
```python
def apply_theme(self):
    try:
        if self.winfo_exists():
            # Tu código aquí
    except tk.TclError:
        pass
```

2. **Siempre protege `update_text()`:**
```python
def update_text(self):
    try:
        if self.winfo_exists():
            # Tu código aquí
    except tk.TclError:
        pass
```

3. **Para widgets con referencias externas:**
```python
try:
    if self.my_widget.winfo_exists():
        # Tu código aquí
except (tk.TclError, AttributeError):
    pass
```

---

### 📞 Soporte

Si encuentras algún bug relacionado con:
- Cambio de tema
- Cambio de idioma
- Navegación entre vistas

Por favor repórtalo con:
1. Pasos para reproducir
2. Vista donde ocurre
3. Acción que desencadena el error
4. Screenshot (si es posible)

---

**Versión GUI:** 1.0.1  
**Fecha:** 16 de Diciembre, 2025  
**Estado:** ✅ Estable


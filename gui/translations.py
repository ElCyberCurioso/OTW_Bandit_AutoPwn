"""
Translation system for multilingual support
Supports: Spanish (es), English (en)
"""

TRANSLATIONS = {
    "es": {
        # Menu principal
        "app_title": "OTW Bandit AutoPwn",
        "main_menu": "Menú Principal",
        "hack_user": "Hackear Usuario",
        "list_info": "Listar Información",
        "edit_info": "Editar Información",
        "delete_info": "Eliminar Información",
        "export_info": "Exportar Información",
        "settings": "Configuración",
        "exit": "Salir",
        
        # Configuración
        "language": "Idioma",
        "theme": "Tema",
        "light_theme": "Claro",
        "dark_theme": "Oscuro",
        "spanish": "Español",
        "english": "Inglés",
        
        # Botones comunes
        "ok": "Aceptar",
        "cancel": "Cancelar",
        "yes": "Sí",
        "no": "No",
        "save": "Guardar",
        "delete": "Eliminar",
        "back": "Volver",
        "refresh": "Actualizar",
        "search": "Buscar",
        "export": "Exportar",
        
        # Lista
        "list_users": "Listar Usuarios",
        "list_passwords": "Listar Contraseñas",
        "list_details": "Listar Detalles",
        "list_tags": "Listar Tags",
        "list_urls": "Listar URLs",
        "list_temp_folders": "Listar Carpetas Temporales",
        "list_notes": "Listar Notas",
        "select_fields": "Seleccionar Campos",
        "all_fields": "Todos los Campos",
        
        # Edición
        "edit_user": "Editar Usuario",
        "update_password": "Actualizar Contraseña",
        "update_temp_folder": "Actualizar Carpeta Temporal",
        "update_notes": "Actualizar Notas",
        "update_sshkey": "Actualizar Clave SSH",
        "select_user": "Seleccionar Usuario",
        "enter_new_value": "Ingrese el nuevo valor",
        "new_password": "Nueva Contraseña",
        "new_temp_folder": "Nueva Carpeta Temporal",
        "new_notes": "Nuevas Notas",
        "select_sshkey_file": "Seleccionar Archivo de Clave SSH",
        
        # Eliminación
        "delete_password": "Eliminar Contraseña",
        "delete_temp_folder": "Eliminar Carpeta Temporal",
        "delete_notes": "Eliminar Notas",
        "delete_sshkey": "Eliminar Clave SSH",
        "confirm_delete": "¿Está seguro de que desea eliminar?",
        "delete_success": "Eliminado exitosamente",
        "delete_error": "Error al eliminar",
        
        # Exportación
        "export_to_pdf": "Exportar a PDF",
        "export_to_excel": "Exportar a Excel",
        "select_export_fields": "Seleccionar Campos a Exportar",
        "filename": "Nombre del Archivo",
        "export_success": "Exportación exitosa",
        "export_error": "Error al exportar",
        
        # Hack
        "hack_mode": "Modo Hack",
        "target_user": "Usuario Objetivo",
        "start_hack": "Iniciar Hack",
        "hack_in_progress": "Hack en progreso...",
        "hack_success": "Hack exitoso",
        "hack_error": "Error en el hack",
        "select_target": "Seleccione el usuario objetivo",
        "stop_hack": "Detener",
        "stopping": "Deteniendo tras el paso actual...",
        "hack_cancelled": "Hack cancelado",
        "start_level": "Desde (nivel)",
        "auto": "Auto",
        "clear": "Limpiar",
        "verify_creds": "Verificar credenciales",
        "creds_valid": "{user}: credenciales válidas",
        "creds_invalid": "{user}: credenciales obsoletas / inválidas",
        "select_user_to_verify": "Seleccione un usuario concreto para verificar.",
        "copy": "Copiar",
        "export_to_json": "Exportar a JSON",
        "export_to_csv": "Exportar a CSV",
        "export_to_markdown": "Exportar a Markdown",
        "progress": "Progreso",
        "solved": "Resueltos",
        "pending": "Pendientes",
        "progress_count": "Resueltos: {count}/{total}",
        
        # Campos de usuario
        "user": "Usuario",
        "password": "Contraseña",
        "details": "Detalles",
        "tags": "Tags",
        "url": "URL",
        "sshkey": "Clave SSH",
        "temp_folder": "Carpeta Temporal",
        "notes": "Notas",
        
        # Mensajes
        "no_data": "No hay datos disponibles",
        "loading": "Cargando...",
        "success": "Éxito",
        "error": "Error",
        "warning": "Advertencia",
        "info": "Información",
        "confirm": "Confirmar",
        "changes_saved": "Cambios guardados exitosamente",
        "operation_cancelled": "Operación cancelada",
        "invalid_input": "Entrada inválida",
        "file_exists": "El archivo ya existe",
        "select_at_least_one": "Seleccione al menos un campo",
        
        # Tabla
        "showing_results": "Mostrando {count} resultados",
        "no_results": "No se encontraron resultados",
        "filter": "Filtrar",
        "clear_filter": "Limpiar Filtro",
    },
    "en": {
        # Main menu
        "app_title": "OTW Bandit AutoPwn",
        "main_menu": "Main Menu",
        "hack_user": "Hack User",
        "list_info": "List Information",
        "edit_info": "Edit Information",
        "delete_info": "Delete Information",
        "export_info": "Export Information",
        "settings": "Settings",
        "exit": "Exit",
        
        # Settings
        "language": "Language",
        "theme": "Theme",
        "light_theme": "Light",
        "dark_theme": "Dark",
        "spanish": "Spanish",
        "english": "English",
        
        # Common buttons
        "ok": "OK",
        "cancel": "Cancel",
        "yes": "Yes",
        "no": "No",
        "save": "Save",
        "delete": "Delete",
        "back": "Back",
        "refresh": "Refresh",
        "search": "Search",
        "export": "Export",
        
        # List
        "list_users": "List Users",
        "list_passwords": "List Passwords",
        "list_details": "List Details",
        "list_tags": "List Tags",
        "list_urls": "List URLs",
        "list_temp_folders": "List Temp Folders",
        "list_notes": "List Notes",
        "select_fields": "Select Fields",
        "all_fields": "All Fields",
        
        # Edit
        "edit_user": "Edit User",
        "update_password": "Update Password",
        "update_temp_folder": "Update Temp Folder",
        "update_notes": "Update Notes",
        "update_sshkey": "Update SSH Key",
        "select_user": "Select User",
        "enter_new_value": "Enter new value",
        "new_password": "New Password",
        "new_temp_folder": "New Temp Folder",
        "new_notes": "New Notes",
        "select_sshkey_file": "Select SSH Key File",
        
        # Delete
        "delete_password": "Delete Password",
        "delete_temp_folder": "Delete Temp Folder",
        "delete_notes": "Delete Notes",
        "delete_sshkey": "Delete SSH Key",
        "confirm_delete": "Are you sure you want to delete?",
        "delete_success": "Deleted successfully",
        "delete_error": "Error deleting",
        
        # Export
        "export_to_pdf": "Export to PDF",
        "export_to_excel": "Export to Excel",
        "select_export_fields": "Select Fields to Export",
        "filename": "Filename",
        "export_success": "Export successful",
        "export_error": "Export error",
        
        # Hack
        "hack_mode": "Hack Mode",
        "target_user": "Target User",
        "start_hack": "Start Hack",
        "hack_in_progress": "Hack in progress...",
        "hack_success": "Hack successful",
        "hack_error": "Hack error",
        "select_target": "Select target user",
        "stop_hack": "Stop",
        "stopping": "Stopping after current step...",
        "hack_cancelled": "Hack cancelled",
        "start_level": "From (level)",
        "auto": "Auto",
        "clear": "Clear",
        "verify_creds": "Verify credentials",
        "creds_valid": "{user}: valid credentials",
        "creds_invalid": "{user}: stale / invalid credentials",
        "select_user_to_verify": "Select a specific user to verify.",
        "copy": "Copy",
        "export_to_json": "Export to JSON",
        "export_to_csv": "Export to CSV",
        "export_to_markdown": "Export to Markdown",
        "progress": "Progress",
        "solved": "Solved",
        "pending": "Pending",
        "progress_count": "Solved: {count}/{total}",
        
        # User fields
        "user": "User",
        "password": "Password",
        "details": "Details",
        "tags": "Tags",
        "url": "URL",
        "sshkey": "SSH Key",
        "temp_folder": "Temp Folder",
        "notes": "Notes",
        
        # Messages
        "no_data": "No data available",
        "loading": "Loading...",
        "success": "Success",
        "error": "Error",
        "warning": "Warning",
        "info": "Information",
        "confirm": "Confirm",
        "changes_saved": "Changes saved successfully",
        "operation_cancelled": "Operation cancelled",
        "invalid_input": "Invalid input",
        "file_exists": "File already exists",
        "select_at_least_one": "Select at least one field",
        
        # Table
        "showing_results": "Showing {count} results",
        "no_results": "No results found",
        "filter": "Filter",
        "clear_filter": "Clear Filter",
    }
}

class Translator:
    """Translation manager"""
    
    def __init__(self, lang="es"):
        self.current_lang = lang
        self.listeners = []
    
    def get(self, key, **kwargs):
        """Get translation for key"""
        text = TRANSLATIONS.get(self.current_lang, {}).get(key, key)
        if kwargs:
            text = text.format(**kwargs)
        return text
    
    def set_language(self, lang):
        """Change language and notify listeners"""
        if lang in TRANSLATIONS:
            self.current_lang = lang
            self._notify_listeners()
    
    def add_listener(self, callback):
        """Add listener for language changes"""
        self.listeners.append(callback)
    
    def _notify_listeners(self):
        """Notify all listeners of language change"""
        for callback in self.listeners:
            callback()

# Global translator instance (seeded from persisted preferences)
from gui.settings_store import load_settings as _load_settings

translator = Translator(_load_settings().get("language", "es"))


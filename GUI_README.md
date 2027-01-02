# 🖥️ OTW Bandit AutoPwn - GUI

Interfaz gráfica moderna y completa para OTW Bandit AutoPwn

## ✨ Características

### 🎨 **Interfaz Moderna**
- Diseño limpio y profesional con **CustomTkinter** (esquinas redondeadas, controles modernos)
- Navegación intuitiva con barra lateral
- Widgets personalizados y consistentes
- Experiencia de usuario optimizada

### 🌓 **Soporte de Temas**
- **Modo Oscuro** (por defecto) - Perfecto para sesiones largas
- **Modo Claro** - Para trabajar en entornos iluminados
- Cambio instantáneo sin reiniciar la aplicación
- Todos los componentes se adaptan automáticamente
- **Se recuerda entre sesiones** (`gui_settings.json`)

### 🌍 **Multiidioma**
- **Español** (por defecto)
- **English**
- Cambio de idioma en tiempo real
- Todas las interfaces traducidas completamente
- **Se recuerda entre sesiones** (`gui_settings.json`)

### 🚀 **Funcionalidades Completas**

#### 1. **Hack Mode** 
- Selección de usuario objetivo
- Explotación automatizada
- Consola de salida en tiempo real
- Ejecución en segundo plano (no bloquea la UI)

#### 2. **List Information**
- Visualización de datos en tabla interactiva
- Selección dinámica de campos a mostrar
- Filtro por usuario (todos o uno concreto) — paridad con `list [USER]`
- Actualización en tiempo real

#### 3. **Edit Information**
- Edición de contraseñas
- Actualización de carpetas temporales
- Modificación de notas con editor de texto
- Selección de archivos SSH Key con explorador

#### 4. **Delete Information**
- Eliminación segura con confirmación
- Selección de campos específicos
- Advertencias claras
- Proceso irreversible protegido

#### 5. **Export Information**
- Exportación a PDF
- Exportación a Excel
- Selección de campos personalizados
- Filtro por usuario (todos o uno concreto) — paridad con `export [USER]`
- Nombre de archivo configurable

#### 6. **Settings**
- Cambio de idioma
- Cambio de tema
- Indicadores de configuración actual

## 📦 Instalación

### Requisitos Previos
```bash
# Python 3.10 o superior
python --version

# Todas las dependencias del proyecto principal
pip install -r requirements.txt
```

### Instalación Rápida
```bash
cd OTW_Bandit_AutoPwn
python main_gui.py
```

¡Eso es todo! La GUI se iniciará automáticamente.

## 🎮 Uso

### Inicio
```bash
python main_gui.py
```

### Navegación

#### Barra Lateral
- **Hack User**: Explotar automáticamente un usuario objetivo
- **List Info**: Visualizar información en tablas
- **Edit Info**: Editar información de usuarios
- **Delete Info**: Eliminar información de usuarios
- **Export Info**: Exportar datos a PDF/Excel
- **Settings**: Configuración de idioma y tema
- **Exit**: Salir de la aplicación

### Atajos de Teclado
- `Ctrl+C`: Salir (en consola de terminal)
- `Esc`: Cerrar ventanas emergentes

## 🎨 Temas

### Tema Oscuro (Dark Mode)
![Dark Theme](docs/screenshots/settings-dark.png)
- Fondo oscuro para reducir fatiga visual
- Colores de acento verdes (estilo hacker)
- Ideal para uso nocturno

### Tema Claro (Light Mode)
![Light Theme](docs/screenshots/settings-light.png)
- Fondo claro para mejor legibilidad
- Colores suaves y profesionales
- Ideal para uso diurno

### Cambiar Tema
1. Haz clic en "Settings" en la barra lateral
2. Selecciona "Dark Theme" o "Light Theme"
3. El tema cambia instantáneamente

## 🌍 Idiomas

### Cambiar Idioma
1. Haz clic en "Settings" (o "Configuración")
2. Selecciona "Spanish" o "English"
3. Toda la interfaz se actualiza automáticamente

### Idiomas Soportados
- 🇪🇸 **Español** - Traducción completa
- 🇬🇧 **English** - Full translation

## 📸 Capturas de Pantalla

### Pantalla Principal
```
┌─────────────────────────────────────────────────────────┐
│  OTW Bandit AutoPwn                                      │
├──────────────┬──────────────────────────────────────────┤
│ [🔨 Hack]    │  Selecciona una opción del menú para     │
│ [📋 List]    │  comenzar la explotación automática      │
│ [✏️ Edit]    │  de los retos de OverTheWire Bandit      │
│ [🗑️ Delete]  │                                          │
│ [💾 Export]  │  [Hack User]  [List Info]                │
│              │                                          │
│ [⚙️ Settings]│                                          │
│ [🚪 Exit]    │                                          │
└──────────────┴──────────────────────────────────────────┘
```

### Vista de Hack
- Selección de usuario objetivo
- Consola de salida en tiempo real
- Botones de inicio y limpieza

### Vista de Lista
- Tabla interactiva con datos
- Checkboxes para seleccionar campos
- Botones de actualización

### Vista de Edición
- Campos de entrada para cada tipo de dato
- Botones de guardado individuales
- Explorador de archivos para SSH keys

## 🔧 Personalización

### Añadir Nuevos Temas
Edita `gui/themes.py`:

```python
THEMES = {
    "mi_tema": {
        "bg": "#color_fondo",
        "fg": "#color_texto",
        "accent": "#color_acento",
        # ... más colores
    }
}
```

### Añadir Nuevas Traducciones
Edita `gui/translations.py`:

```python
TRANSLATIONS = {
    "fr": {  # Francés
        "app_title": "OTW Bandit AutoPwn",
        "hack_user": "Pirater l'utilisateur",
        # ... más traducciones
    }
}
```

## 🐛 Solución de Problemas

### La GUI no inicia
```bash
# Verifica las dependencias (incluye customtkinter)
pip install -r requirements.txt

# Verifica que tkinter esté instalado (base de CustomTkinter)
python -m tkinter

# Ejecuta con detalles de error
python main_gui.py
```

### Los colores no se ven bien
- Cambia entre tema claro y oscuro en Settings
- Verifica que tu terminal soporte colores
- En Windows, usa Windows Terminal (recomendado)

### El texto aparece cortado
- Ajusta el tamaño de la ventana
- La ventana es redimensionable
- Tamaño mínimo: 1000x600px
- Tamaño recomendado: 1200x700px

### Errores al hackear usuarios
- Verifica que tengas conexión a internet
- Asegúrate de tener credenciales en `.info.json`
- Revisa los logs en la consola de la aplicación

## 📝 Estructura del Proyecto GUI

```
gui/
├── __init__.py              # Inicialización del módulo
├── main_window.py           # Ventana principal (ctk.CTk)
├── themes.py                # Sistema de temas (+ sync de appearance de CTk)
├── translations.py          # Sistema de traducciones
├── settings_store.py        # Persistencia de tema/idioma (gui_settings.json)
├── widgets.py               # Widgets CustomTkinter personalizados
└── views/                   # Vistas de la aplicación
    ├── __init__.py
    ├── hack_view.py         # Vista de hacking
    ├── list_view.py         # Vista de listado
    ├── edit_view.py         # Vista de edición
    ├── delete_view.py       # Vista de eliminación
    ├── export_view.py       # Vista de exportación
    └── settings_view.py     # Vista de configuración
```

## 🎯 Roadmap

### Próximas Características
- [ ] Soporte para más temas personalizados
- [ ] Más idiomas (Francés, Alemán, etc.)
- [ ] Modo de pantalla completa
- [ ] Atajos de teclado configurables
- [ ] Historial de acciones
- [ ] Gráficos y estadísticas
- [ ] Exportación a más formatos
- [ ] Modo oscuro automático según hora del día

## 🤝 Contribuir

¿Quieres mejorar la GUI? ¡Genial!

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Añade tus cambios en `gui/`
4. Haz commit (`git commit -am 'Añadir nueva funcionalidad'`)
5. Push (`git push origin feature/nueva-funcionalidad`)
6. Crea un Pull Request

## 📄 Licencia

MIT License - Igual que el proyecto principal

## 👥 Créditos

- **GUI Design**: Interfaz moderna con tkinter
- **Icons**: Emojis Unicode
- **Inspiration**: Herramientas modernas de hacking

---

**¡Disfruta de la nueva interfaz gráfica!** 🎉

Si encuentras algún bug o tienes sugerencias, no dudes en abrir un issue en GitHub.


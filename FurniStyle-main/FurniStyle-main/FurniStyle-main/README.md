# FurniStyle

Checklist de Fases de Desarrollo

FASE 1: Fundación (Primeros ajustes)

✅ Estructura de carpetas - Crear toda la organización

✅ requirements.txt - Definir dependencias

✅ config/settings.py - Configuraciones centralizadas

✅ database/setup.py - Crear tablas de la base de datos

✅ database/connection.py - Gestión de conexiones a SQLite


FASE 2: Autenticación (Antes de cualquier funcionalidad)

✅ auth/authentication.py - Sistema de login/registro

✅ auth/permissions.py - Control de roles

✅ views/login_view.py - Pantalla de inicio de sesión

✅ views/register_view.py - Pantalla de registro

✅ main.py (básico) - Punto de entrada con navegación a login


FASE 3: Funcionalidad Core (El corazón de la app)

✅ models/mueble.py - Modelo de datos de muebles

✅ database/queries.py - CRUD de muebles

✅ utils/validators.py - Validaciones de datos

📝 views/dashboard_view.py - Pantalla principal

❌ views/muebles_view.py - Gestión de muebles (agregar, editar, ver)

FASE 4: Búsqueda y Filtros (Mejorar la experiencia del usuario)

❌ utils/search.py - Lógica de búsqueda

❌ components/search_bar.py - Componente de búsqueda

❌ components/filter_panel.py - Panel de filtros

❌ components/mueble_card.py - Tarjetas para mostrar muebles

FASE 5: Códigos QR (Identificación única)

❌ utils/qr_generator.py - Generar códigos QR

❌ Integrar QR en la creación de muebles

❌ Mostrar QR en las vistas de muebles

FASE 6: Reportes (Solo Alto Mando)

❌ utils/pdf_generator.py - Generar PDFs

❌ views/reportes_view.py - Pantalla de reportes

❌ Implementar diferentes tipos de reportes

FASE 7: Pulido y Extras (Mejoras finales)

❌ components/navbar.py - Barra de navegación

❌ views/perfil_view.py - Perfil de usuario

❌ Mejoras visuales y UX

❌ Testing y corrección de bugs

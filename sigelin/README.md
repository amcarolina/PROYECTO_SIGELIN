# PROYECTO SIGELIN
**Nombre de los integrantes:** [Alejandra Maya / Ruben Legua / Daniela Quiliñan / José Romero]  
**Carrera:** Ingeniería en Informática / Ingeniería en ciberseguridad
**Institución:** INACAP Santiago Sur
**Versión:** 1.0 — Octubre 2025



## Objetivo general de SIGELIN:
Desarrollar una plataforma web que permita gestionar el inventario, mantenimiento y seguimiento de equipos de laboratorio, con trazabilidad completa de stock y tickets de reparación.



## Tecnologías utilizadas en el proyecto:
- Python 3.11  
- Django 5.2.7  
- SQLite3
- Bootstrap 5.3 + Animate.css  
- HTML5 / CSS3 / JavaScript  



## Estructura del proyecto: 
SIGELIN/
│
├── sigelin/
├── ui/
├── templates/
├── static/
├── staticfiles/
├── manage.py
└── README.md



## Instalación: 
- pip install -r requirements.txt
- python manage.py migrate
- python manage.py createsuperuser
- python manage.py runserver




## Módulos del sistema

1.  Módulo de Equipos:
   - Registra, visualiza y actualiza los equipos existentes en los laboratorios.
   - Permite identificar estado, responsable y ubicación.
   - Soporta búsqueda y clasificación por tipo de equipo.

2.  Módulo de Tickets:
   - Gestiona los reportes de fallas e incidencias técnicas.
   - Permite asignar técnicos, modificar el estado del ticket (abierto/cerrado).
   - Almacena el historial de mantenimiento de cada equipo.

3.   Módulo de Stock:
   - Controla los repuestos, componentes y materiales disponibles.
   - Genera alertas automáticas cuando el inventario baja del nivel mínimo.
   - Permite registrar, editar o eliminar elementos del inventario.

4.   Módulo de Usuarios:
   - Administra la autenticación y gestión de cuentas.
   - Ofrece registro, inicio/cierre de sesión y actualización de perfil.
   - Garantiza la seguridad mediante validación de contraseñas y permisos.

5.  Módulo de Reportes:
   - Reúne información estadística sobre equipos, tickets y stock.
   - Permite generar reportes de fallas frecuentes y uso de materiales.
   - Facilita la toma de decisiones mediante datos consolidados.



## Seguridad implementada en el proyecto: 
- Validación de contraseñas seguras (`AUTH_PASSWORD_VALIDATORS`)
- Tokens CSRF en formularios (`{% csrf_token %}`)
- Autenticación con `authenticate()` y `login_required`
- Cookies seguras y cabeceras HTTP (`SESSION_COOKIE_SECURE`, `X_FRAME_OPTIONS`)
- Restricción de acceso a usuarios autenticados


## Colaboración y documentación:
- Código documentado con docstrings en vistas y formularios.  
- Documentación técnica y de pruebas en `/docs/`.  
- Estilo visual coherente con los lineamientos institucionales (INACAP).  
- Control de versiones mediante Git (si aplica).


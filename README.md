# Proyecto Django - Blog

## Descripción
Proyecto web desarrollado con Django como continuación del trabajo del Módulo 7. Incluye una página de inicio y una sección "Acerca de", con plantillas HTML y estilos CSS propios.

## Tecnologías utilizadas
- Python
- Django
- HTML
- CSS
- SQLite

## Estructura del proyecto
- `blog_project/`: configuración principal del proyecto.
- `posts/`: aplicación del blog.
- `posts/templates/posts/`: plantillas HTML.
- `posts/static/posts/css/`: hoja de estilos CSS.

## Instalación y ejecución

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/agusmachado7474-beep/Pre-entrega-8.git
   ```

2. Ingresar a la carpeta del proyecto:
   ```bash
   cd Pre-entrega-8
   ```

3. Crear y activar un entorno virtual:
   ```bash
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Instalar Django:
   ```bash
   py -m pip install django
   ```

5. Aplicar las migraciones:
   ```bash
   py manage.py migrate
   ```

6. Iniciar el servidor:
   ```bash
   py manage.py runserver
   ```

7. Abrir en el navegador:
   `http://127.0.0.1:8000/`

## Secciones disponibles
- **Inicio:** página principal del blog.
- **Acerca de:** información sobre el proyecto.

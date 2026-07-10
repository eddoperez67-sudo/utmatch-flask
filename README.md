# UTMatch Flask

Proyecto base en Python + Flask inspirado en el mockup de UTMatch, con rutas HTML y conexión a MySQL usando XAMPP.

## Requisitos

- Python 3.10 o superior
- XAMPP con Apache y MySQL activos
- phpMyAdmin o consola MySQL

## Instalación

1. Abre XAMPP e inicia MySQL.
2. Entra a phpMyAdmin e importa `schema.sql`.
3. Crea un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Instala dependencias:

```powershell
pip install -r requirements.txt
```

5. Copia `.env.example` como `.env` y ajusta los datos si tu MySQL tiene contraseña.

6. Ejecuta el proyecto:

```powershell
flask --app app run --debug
```

7. Abre `http://127.0.0.1:5000`.

## Rutas incluidas

- `/` página inicial con mockup funcional
- `/registro` formulario de creación de cuenta
- `/login` inicio de sesión
- `/explorar` vista protegida para perfiles
- `/sobre-nosotros`
- `/ayuda`
- `/logout`

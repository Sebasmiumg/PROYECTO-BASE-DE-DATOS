# AeroTrack — Sistema de Gestión de Aeropuerto
**Bases de Datos II · Universidad Mariano Gálvez de Guatemala · 2026**
Integrantes: Selvin Vasquez, Jason Martinez, Jose Rossa

---

## Requisitos
- Python 3.10+
- pip

## Instalación y ejecución

```bash
# 1. Entrar a la carpeta
cd aerotrack

# 2. Crear entorno virtual
python3 -m venv entorno

# 3. Activar entorno (Mac/Linux)
source entorno/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Correr la aplicación
python3 app.py
```

Abrir http://127.0.0.1:5000 en el navegador.

---

## Estructura del proyecto

```
aerotrack/
├── app.py              ← punto de entrada principal
├── base_datos.py       ← conexión BD y datos de prueba
├── requirements.txt
├── .env                ← variables de entorno (NO subir a git)
├── .gitignore
├── plantillas/
│   ├── base.html       ← plantilla base con navbar y footer
│   ├── inicio.html     ← dashboard principal
│   ├── vuelos.html     ← módulo CRUD vuelos
│   ├── pasajeros.html  ← módulo CRUD pasajeros
│   ├── puertas.html    ← módulo CRUD puertas de embarque
│   ├── tripulacion.html← módulo CRUD tripulación
│   └── error.html      ← página de errores
└── estaticos/
    ├── css/
    │   └── estilos.css
    └── js/
        └── app.js
```

---

## Conectar la base de datos

Cuando el grupo tenga SQL Server listo:

1. Editar `.env` y agregar los datos del servidor
2. En `base_datos.py`, descomentar la función `obtener_conexion()` y `ejecutar_sp()`
3. En `app.py`, reemplazar cada función `obtener_X()` con la llamada al stored procedure correspondiente

```python
# ejemplo: reemplazar en app.py
def obtener_vuelos():
    return ejecutar_sp('SP_ObtenerVuelos')  # en lugar de DATOS_PRUEBA
```

---

## Seguridad implementada

- Cabeceras HTTP de seguridad (X-Frame-Options, CSP, X-XSS-Protection, etc.)
- Variables de entorno para credenciales (nunca en el código)
- Jinja2 auto-escapa el HTML (protección contra XSS)
- La app solo accede a la BD mediante stored procedures (nunca SQL directo)
- `.env` en `.gitignore` para no exponer credenciales

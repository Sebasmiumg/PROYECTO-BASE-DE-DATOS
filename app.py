# AeroTrack - Sistema de Gestión de Aeropuerto
# Bases de Datos II - Universidad Mariano Gálvez de Guatemala
# Integrantes: Selvin Vasquez, Jason Martinez, Jose Rossa

import os
from flask import Flask, render_template, abort
from dotenv import load_dotenv
from base_datos import DATOS_PRUEBA

# cargar variables de entorno
load_dotenv()

# -------------------------------------------------------------------
# CONFIGURACION DE LA APP
# -------------------------------------------------------------------
app = Flask(
    __name__,
    template_folder='plantillas',
    static_folder='estaticos'
)

app.config['SECRET_KEY']           = os.getenv('SECRET_KEY', 'dev-key-cambiar-en-produccion')
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# -------------------------------------------------------------------
# CABECERAS DE SEGURIDAD
# Evitan que el frontend filtre informacion del backend
# y protegen contra XSS, clickjacking y sniffing
# -------------------------------------------------------------------
@app.after_request
def agregar_cabeceras_seguridad(response):
    response.headers['X-Content-Type-Options']  = 'nosniff'
    response.headers['X-Frame-Options']         = 'DENY'
    response.headers['X-XSS-Protection']        = '1; mode=block'
    response.headers['Referrer-Policy']         = 'strict-origin-when-cross-origin'
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' cdn.tailwindcss.com; "
        "style-src 'self' 'unsafe-inline' fonts.googleapis.com cdn.tailwindcss.com; "
        "font-src 'self' fonts.gstatic.com; "
        "img-src 'self' data:; "
        "connect-src 'self';"
    )
    # evitar que se indexe en buscadores (es sistema interno)
    response.headers['X-Robots-Tag'] = 'noindex, nofollow'
    return response

# -------------------------------------------------------------------
# FUNCIONES AUXILIARES DE DATOS
# Cuando este lista la BD, solo se cambia esta seccion
# -------------------------------------------------------------------
def obtener_vuelos():
    # TODO: reemplazar con llamada a SP_ObtenerVuelos
    return DATOS_PRUEBA['vuelos']

def obtener_pasajeros():
    # TODO: reemplazar con llamada a SP_GestionarPasajero 'SELECT'
    return DATOS_PRUEBA['pasajeros']

def obtener_puertas():
    # TODO: reemplazar con consulta a tabla PuertaEmbarque
    return DATOS_PRUEBA['puertas']

def obtener_tripulacion():
    # TODO: reemplazar con llamada a SP_GestionarTripulante 'SELECT'
    return DATOS_PRUEBA['tripulacion']

def obtener_resumen():
    vuelos     = obtener_vuelos()
    pasajeros  = obtener_pasajeros()
    puertas    = obtener_puertas()
    tripulacion = obtener_tripulacion()
    # TODO: reemplazar con llamada a SP_ResumenDashboard
    return {
        'vuelos_activos':      len([v for v in vuelos if v['estado'] not in ['Cancelado', 'Aterrizado']]),
        'pasajeros_hoy':       len(pasajeros),
        'puertas_en_uso':      len([p for p in puertas if p['estado'] == 'Ocupada']),
        'tripulantes_activos': len([t for t in tripulacion if t['estado'] == 'En vuelo']),
    }

# -------------------------------------------------------------------
# RUTAS
# -------------------------------------------------------------------
@app.route('/')
def inicio():
    return render_template(
        'inicio.html',
        vuelos=obtener_vuelos()[:4],
        resumen=obtener_resumen()
    )

@app.route('/vuelos')
def vuelos():
    return render_template('vuelos.html', vuelos=obtener_vuelos())

@app.route('/pasajeros')
def pasajeros():
    return render_template('pasajeros.html', pasajeros=obtener_pasajeros())

@app.route('/puertas')
def puertas():
    return render_template('puertas.html', puertas=obtener_puertas())

@app.route('/tripulacion')
def tripulacion():
    return render_template('tripulacion.html', tripulacion=obtener_tripulacion())

# -------------------------------------------------------------------
# MANEJO DE ERRORES
# -------------------------------------------------------------------
@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('error.html', codigo=404, mensaje='Página no encontrada'), 404

@app.errorhandler(500)
def error_interno(e):
    return render_template('error.html', codigo=500, mensaje='Error interno del servidor'), 500

# -------------------------------------------------------------------
# PUNTO DE ENTRADA
# -------------------------------------------------------------------
if __name__ == '__main__':
    print("=" * 50)
    print("  AeroTrack - Sistema de Gestión de Aeropuerto")
    print("  Bases de Datos II - UMG 2026")
    print("=" * 50)
    print("  Abrí http://127.0.0.1:5000 en tu navegador")
    print("=" * 50)
    app.run(debug=os.getenv('FLASK_DEBUG', 'True') == 'True')

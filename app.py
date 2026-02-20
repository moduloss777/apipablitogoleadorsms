from flask import Flask, render_template, request, jsonify, redirect
import sqlite3
import string
import random
from datetime import datetime
import os

app = Flask(__name__)

# Configuración
DATABASE = 'shortener.db'

def get_db():
    """Obtener conexión a la base de datos"""
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    """Inicializar base de datos"""
    db = get_db()
    db.executescript('''
        CREATE TABLE IF NOT EXISTS campanas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            url_destino TEXT NOT NULL,
            rotar_cada INTEGER DEFAULT 15,
            cantidad_urls INTEGER DEFAULT 10,
            activa INTEGER DEFAULT 1,
            creada_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campana_id INTEGER NOT NULL,
            codigo TEXT UNIQUE NOT NULL,
            usos INTEGER DEFAULT 0,
            max_usos INTEGER NOT NULL,
            activa INTEGER DEFAULT 1,
            creada_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campana_id) REFERENCES campanas (id)
        );

        CREATE TABLE IF NOT EXISTS clicks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url_id INTEGER NOT NULL,
            ip TEXT,
            user_agent TEXT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (url_id) REFERENCES urls (id)
        );
    ''')
    db.commit()
    db.close()

def generar_codigo(longitud=6):
    """Generar código aleatorio para URL corta"""
    caracteres = string.ascii_letters + string.digits
    while True:
        codigo = ''.join(random.choice(caracteres) for _ in range(longitud))
        db = get_db()
        existe = db.execute('SELECT id FROM urls WHERE codigo = ?', (codigo,)).fetchone()
        db.close()
        if not existe:
            return codigo

@app.route('/')
def index():
    """Página principal - Panel de control"""
    return render_template('index.html')

@app.route('/api/campanas', methods=['GET'])
def obtener_campanas():
    """Obtener todas las campañas"""
    db = get_db()
    campanas = db.execute('''
        SELECT c.*, 
               COUNT(u.id) as total_urls,
               SUM(u.usos) as total_usos
        FROM campanas c
        LEFT JOIN urls u ON c.id = u.campana_id
        GROUP BY c.id
        ORDER BY c.creada_en DESC
    ''').fetchall()
    db.close()
    
    return jsonify([dict(c) for c in campanas])

@app.route('/api/campanas', methods=['POST'])
def crear_campana():
    """Crear nueva campaña con URLs dinámicas"""
    data = request.get_json()
    
    nombre = data.get('nombre')
    url_destino = data.get('url_destino')
    rotar_cada = int(data.get('rotar_cada', 15))
    cantidad_urls = int(data.get('cantidad_urls', 10))
    
    if not nombre or not url_destino:
        return jsonify({'status': 'error', 'message': 'Faltan datos'}), 400
    
    # Agregar https:// si no tiene protocolo
    if not url_destino.startswith(('http://', 'https://')):
        url_destino = 'https://' + url_destino
    
    db = get_db()
    
    # Crear campaña
    cursor = db.execute('''
        INSERT INTO campanas (nombre, url_destino, rotar_cada, cantidad_urls)
        VALUES (?, ?, ?, ?)
    ''', (nombre, url_destino, rotar_cada, cantidad_urls))
    
    campana_id = cursor.lastrowid
    
    # Generar URLs cortas
    urls_generadas = []
    for i in range(cantidad_urls):
        codigo = generar_codigo()
        db.execute('''
            INSERT INTO urls (campana_id, codigo, max_usos)
            VALUES (?, ?, ?)
        ''', (campana_id, codigo, rotar_cada))
        urls_generadas.append(codigo)
    
    db.commit()
    db.close()
    
    return jsonify({
        'status': 'ok',
        'campana_id': campana_id,
        'urls_generadas': urls_generadas
    })

@app.route('/api/campanas/<int:campana_id>', methods=['DELETE'])
def eliminar_campana(campana_id):
    """Eliminar campaña y sus URLs"""
    db = get_db()
    db.execute('DELETE FROM urls WHERE campana_id = ?', (campana_id,))
    db.execute('DELETE FROM campanas WHERE id = ?', (campana_id,))
    db.commit()
    db.close()
    
    return jsonify({'status': 'ok'})

@app.route('/api/campanas/<int:campana_id>/urls', methods=['GET'])
def obtener_urls_campana(campana_id):
    """Obtener todas las URLs de una campaña"""
    db = get_db()
    urls = db.execute('''
        SELECT u.*, 
               (SELECT COUNT(*) FROM clicks WHERE url_id = u.id) as clicks
        FROM urls u
        WHERE u.campana_id = ?
        ORDER BY u.id ASC
    ''', (campana_id,)).fetchall()
    db.close()
    
    return jsonify([dict(u) for u in urls])

@app.route('/api/link-dinamico/<int:campana_id>', methods=['GET'])
def obtener_link_dinamico(campana_id):
    """Obtener link dinámico actual de una campaña"""
    db = get_db()
    
    # Buscar URL activa con menos usos
    url = db.execute('''
        SELECT * FROM urls
        WHERE campana_id = ? AND activa = 1 AND usos < max_usos
        ORDER BY usos ASC, id ASC
        LIMIT 1
    ''', (campana_id,)).fetchone()
    
    if not url:
        # Si todas están llenas, buscar la primera activa
        url = db.execute('''
            SELECT * FROM urls
            WHERE campana_id = ? AND activa = 1
            ORDER BY id ASC
            LIMIT 1
        ''', (campana_id,)).fetchone()
    
    db.close()
    
    if url:
        # Obtener dominio configurado o usar localhost
        dominio = os.environ.get('DOMINIO', 'localhost:5000')
        protocolo = 'https://' if 'localhost' not in dominio else 'http://'
        
        return jsonify({
            'status': 'ok',
            'url_corta': f"{protocolo}{dominio}/{url['codigo']}",
            'codigo': url['codigo'],
            'usos': url['usos'],
            'max_usos': url['max_usos']
        })
    
    return jsonify({'status': 'error', 'message': 'No hay URLs disponibles'}), 404

@app.route('/api/registrar-uso/<codigo>', methods=['POST'])
def registrar_uso(codigo):
    """Registrar uso de una URL (llamado desde SMS app)"""
    db = get_db()
    
    # Incrementar contador
    db.execute('UPDATE urls SET usos = usos + 1 WHERE codigo = ?', (codigo,))
    db.commit()
    db.close()
    
    return jsonify({'status': 'ok'})

@app.route('/api/stats', methods=['GET'])
def obtener_estadisticas():
    """Obtener estadísticas globales"""
    db = get_db()
    
    stats = db.execute('''
        SELECT 
            COUNT(DISTINCT c.id) as total_campanas,
            COUNT(DISTINCT u.id) as total_urls,
            SUM(u.usos) as total_usos,
            COUNT(DISTINCT cl.id) as total_clicks
        FROM campanas c
        LEFT JOIN urls u ON c.id = u.campana_id
        LEFT JOIN clicks cl ON u.id = cl.url_id
    ''').fetchone()
    
    db.close()
    
    return jsonify(dict(stats))

@app.route('/<codigo>')
def redirigir(codigo):
    """Redirigir URL corta a destino"""
    db = get_db()
    
    # Buscar URL
    url = db.execute('''
        SELECT u.*, c.url_destino
        FROM urls u
        JOIN campanas c ON u.campana_id = c.id
        WHERE u.codigo = ? AND u.activa = 1
    ''', (codigo,)).fetchone()
    
    if not url:
        db.close()
        return render_template('404.html'), 404
    
    # Registrar click
    ip = request.remote_addr
    user_agent = request.headers.get('User-Agent', '')
    
    db.execute('''
        INSERT INTO clicks (url_id, ip, user_agent)
        VALUES (?, ?, ?)
    ''', (url['id'], ip, user_agent))
    
    # Incrementar contador de usos
    db.execute('UPDATE urls SET usos = usos + 1 WHERE id = ?', (url['id'],))
    
    db.commit()
    db.close()
    
    # Redirigir
    return redirect(url['url_destino'])

@app.route('/health')
def health():
    """Health check para Render"""
    return jsonify({'status': 'ok'})

# Inicializar BD al arrancar
with app.app_context():
    init_db()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=False, host='0.0.0.0', port=port)

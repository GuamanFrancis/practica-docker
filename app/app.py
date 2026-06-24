from flask import Flask, render_template, jsonify, request
import pymysql
import socket
import os

app = Flask(__name__)

# Configuración de conexiones de Base de Datos
# El balanceador de base de datos distribuye las lecturas sobre los esclavos (solo lectura)
DB_READ_HOST = os.environ.get('DB_READ_HOST', 'balanceador-infraestructura')
# La escritura debe realizarse directamente sobre el maestro
DB_WRITE_HOST = os.environ.get('DB_WRITE_HOST', 'nodo-maestro')

DB_PORT = int(os.environ.get('DB_PORT', 3306))
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'root_password')
DB_NAME = os.environ.get('DB_NAME', 'catalogodb')

def get_db_connection(host):
    return pymysql.connect(
        host=host,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    # Obtener el nombre del contenedor web actual
    web_server_name = socket.gethostname()
    return render_template('index.html', web_server=web_server_name)

@app.route('/api/provincias', methods=['GET'])
def get_provincias():
    try:
        # Las lecturas van al balanceador de base de datos
        conn = get_db_connection(DB_READ_HOST)
        with conn.cursor() as cursor:
            # Seleccionamos también el @@server_id para saber cuál nodo respondió la petición
            cursor.execute("SELECT nombre, capital, area, poblacion, @@server_id AS db_server_id FROM provincias;")
            provincias = cursor.fetchall()
        conn.close()
        
        # Encontrar cuál base de datos respondió mapeando su server_id
        db_server_map = {
            1: "nodo-maestro (1)",
            2: "nodo-esclavo-1 (2)",
            3: "nodo-esclavo-2 (3)",
            4: "nodo-esclavo-3 (4)"
        }
        
        for p in provincias:
            # Convertir decimal a float para JSON serializability
            p['area'] = float(p['area'])
            srv_id = p['db_server_id']
            p['db_server_name'] = db_server_map.get(srv_id, f"Desconocido ({srv_id})")
            
        return jsonify({
            "status": "success",
            "data": provincias,
            "web_server": socket.gethostname()
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e),
            "web_server": socket.gethostname()
        }), 500

@app.route('/api/provincias/<nombre>', methods=['GET'])
def get_provincia(nombre):
    try:
        # Lectura balanceada de base de datos
        conn = get_db_connection(DB_READ_HOST)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT nombre, capital, area, poblacion, @@server_id AS db_server_id FROM provincias WHERE nombre = %s;",
                (nombre,)
            )
            provincia = cursor.fetchone()
        conn.close()
        
        if not provincia:
            return jsonify({"status": "error", "message": "Provincia no encontrada"}), 404
            
        provincia['area'] = float(provincia['area'])
        
        db_server_map = {
            1: "nodo-maestro (1)",
            2: "nodo-esclavo-1 (2)",
            3: "nodo-esclavo-2 (3)",
            4: "nodo-esclavo-3 (4)"
        }
        srv_id = provincia['db_server_id']
        provincia['db_server_name'] = db_server_map.get(srv_id, f"Desconocido ({srv_id})")
        
        return jsonify({
            "status": "success",
            "data": provincia,
            "web_server": socket.gethostname()
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e),
            "web_server": socket.gethostname()
        }), 500

@app.route('/api/provincias/update', methods=['POST'])
def update_provincia():
    try:
        data = request.get_json()
        nombre = data.get('nombre')
        poblacion = data.get('poblacion')
        
        if not nombre or poblacion is None:
            return jsonify({"status": "error", "message": "Faltan parámetros 'nombre' o 'poblacion'"}), 400
            
        # Las escrituras se hacen directamente en el nodo maestro
        conn = get_db_connection(DB_WRITE_HOST)
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE provincias SET poblacion = %s WHERE nombre = %s;",
                (int(poblacion), nombre)
            )
            conn.commit()
            rows_affected = cursor.rowcount
        conn.close()
        
        if rows_affected == 0:
            return jsonify({"status": "error", "message": "No se actualizó ninguna provincia (puede que no exista o el valor sea el mismo)"}), 404
            
        return jsonify({
            "status": "success",
            "message": f"Población de {nombre} actualizada a {poblacion}.",
            "web_server": socket.gethostname(),
            "write_server": "nodo-maestro (1)"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e),
            "web_server": socket.gethostname()
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

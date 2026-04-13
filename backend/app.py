from flask import Flask, jsonify, request
from redis import Redis
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

#conexion al contenedor de Redis
r = Redis(host='redis-db', port=6379, decode_responses=True)

#2) Cliente para agregar lugares
@app.route('/agregar', methods=['POST'])
def agregar():
    data = request.json
    # GEOADD grupo longitud latitud nombre
    r.geoadd(data['grupo'], (data['lng'], data['lat'], data['nombre']))
    return jsonify({"status": "Lugar agregado con éxito"}), 201

#3) Listar en radio de 5km
@app.route('/cerca', methods=['GET'])
def buscar_cerca():
    grupo = request.args.get('grupo')
    u_lat = float(request.args.get('lat'))
    u_lng = float(request.args.get('lng'))
    
    #buscamos en radio de 5km y traemos la distancia
    res = r.georadius(grupo, u_lng, u_lat, 5, unit='km', withdist=True)
    lista = [{"nombre": r[0], "distancia": r[1]} for r in res]
    return jsonify(lista)

#4) Distancia especifica
@app.route('/distancia_exacta', methods=['GET'])
def distancia_exacta():
    grupo = request.args.get('grupo')
    nombre_lugar = request.args.get('nombre')
    u_lat = float(request.args.get('lat'))
    u_lng = float(request.args.get('lng'))
    
    #metemos al usuario temporalmente en el mismo grupo
    r.geoadd(grupo, (u_lng, u_lat, "temp_user"))
    
    #calculamos la distancia entre el usuario y el lugar
    dist = r.geodist(grupo, nombre_lugar, "temp_user", unit='km')
    
    #borramos al usuario del grupo para que no ensucie los proximos resultados 
    r.zrem(grupo, "temp_user")
    
    return jsonify({"distancia": dist})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
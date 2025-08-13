from flask import Flask, render_template
from flask.globals import request

app = Flask(__name__)

# Variable global para almacenar la última persona ingresada
ultima_persona = {}

@app.route("/")
def index():
    return render_template("index.html", data={})

@app.route("/agregar_persona", methods=['POST'])
def agregar_persona():
    global ultima_persona
    
    if (request.method=='POST'):
        documento = request.form['documento']
        nombre = request.form['nombre']
        edad = request.form['edad']
        
        personaIngresada = {
            "documento": documento,
            "nombre": nombre,
            "edad": edad
        }
        
        # Almacenar la persona para la página de respuesta
        ultima_persona = personaIngresada
        
        datos = "\n<<<DATOS>>>\n"
        datos += f"Documento: {documento}\n"
        datos += f"Nombre: {nombre}\n"
        datos += f"Edad: {edad}\n"
        print(datos)
    
    return render_template("index.html", data=personaIngresada)

@app.route('/respuesta')
def respuesta():
    if ultima_persona:
        mensaje = f"Documento: {ultima_persona['documento']}, Nombre: {ultima_persona['nombre']}, Edad: {ultima_persona['edad']}"
    else:
        mensaje = "No hay datos disponibles"
    
    return render_template('respuesta.html', data=mensaje)

@app.route('/buscar')
def buscar():
    return render_template('index.html', data={})

@app.route('/about')
def about():
    return render_template('base.html')

if __name__ == "__main__":
    app.run(debug=True)
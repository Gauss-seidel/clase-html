from flask import Flask, request, render_template

app = Flask(__name__)

# Lista de palabras para el GET
palabras = ['manzana', 'banana', 'cereza', 'naranja']

# Diccionario para correos y contraseñas (POST)
usuarios = {}

@app.route('/')
def index():
    return render_template('index.html')

# GET: buscar palabra en la lista
@app.route('/buscar', methods=['GET'])
def buscar():
    palabra = request.args.get('palabra', '')
    encontrada = palabra in palabras
    return render_template('resultado_get.html', palabra=palabra, encontrada=encontrada)

# POST: registrar correo y contraseña
@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email', '')
    clave = request.form.get('clave', '')
    if email and clave:
        usuarios[email] = clave
    return render_template('resultado_post.html', usuarios=usuarios)

if __name__ == '__main__':
    app.run(debug=True)

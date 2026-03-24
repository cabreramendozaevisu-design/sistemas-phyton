from flask import Flask, request, render_template
from matematicas import sumar, restar, multiplicar, dividir, potencia, saludo
from texto import a_mayusculas, a_minusculas, quitar_espacios, invertir_texto, contar_palabras
from validacion import validar_usuario

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/procesar', methods=['POST'])
def procesar():
    accion = request.form['accion']

    # Matemáticas
    if accion in ['sumar', 'restar', 'multiplicar', 'dividir', 'potencia']:
        a = float(request.form['a'])
        b = float(request.form['b'])
        if accion == 'sumar': resultado = sumar(a,b)
        elif accion == 'restar': resultado = restar(a,b)
        elif accion == 'multiplicar': resultado = multiplicar(a,b)
        elif accion == 'dividir': resultado = dividir(a,b)
        else: resultado = potencia(a,b)

    # Texto
    elif accion in ['mayus','minus','quitar','invertir','contar']:
        texto = request.form['texto']
        if accion == 'mayus': resultado = a_mayusculas(texto)
        elif accion == 'minus': resultado = a_minusculas(texto)
        elif accion == 'quitar': resultado = quitar_espacios(texto)
        elif accion == 'invertir': resultado = invertir_texto(texto)
        else: resultado = contar_palabras(texto)

    # Saludo
    elif accion == 'saludo':
        nombre = request.form['nombre']
        resultado = saludo(nombre)

    # Login
    elif accion == 'login':
        usuario = request.form['usuario']
        password = request.form['password']
        if validar_usuario(usuario, password):
            resultado = "Inicio de sesión correcto ✅"
        else:
            resultado = "Usuario o contraseña incorrectos ❌"

    return render_template('resultado.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
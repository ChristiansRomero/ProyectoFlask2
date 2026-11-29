# 1 CREACIÓN INSTANCIA DE APLICACIÓN CON FLASK
from flask import Flask, render_template, request

app = Flask(__name__)
# 2 DEFINICIÓN DE RUTAS
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')

@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')

# 3 FUNCIONES
@app.route('/ejercicio1', methods=['GET', 'POST'])
def compra():
    # 3.1 RECIBIR Y GUARDAR DATOS RECIBIDOS DESDE EL FORMULARIO
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = request.form['edad']
        cant_tarros = request.form['numero']

        # 3.2 CONVERSIÓN DATOS RECIBIDOS A TIPO INTEGER
        edad = int(edad)
        cant_tarros = int(cant_tarros)

        # 3.3 VARIABLES A UTILIZAR PARA CÁLCULOS
        valor_tarro = 9000
        total_descuento = 0
        total_sd = valor_tarro * cant_tarros

        # 3.4 VARIABLES TIPO STRING CON CADENA DE TEXTO
        string = 'Nombre del cliente: '
        string2 = 'Total sin descuento: '
        string3 = 'El descuento es: '
        string4 = 'El total a pagar es de: '

        # 3.4 ESTRUCTURA CONDICIONAL IF
        if edad >= 18 and edad <= 30:
            descuento = valor_tarro/100*15
            total_descuento = descuento * cant_tarros
            total = valor_tarro * cant_tarros - total_descuento
        elif edad > 30:
            descuento = valor_tarro/100*25
            total_descuento = descuento * cant_tarros
            total = valor_tarro * cant_tarros - total_descuento
        elif edad < 18:
            descuento = valor_tarro
            total = descuento * cant_tarros

        return render_template('ejercicio1.html', nombre=nombre, total_sd=total_sd,
                               total_descuento=total_descuento, total_pagar=total,
                               string=string, string2=string2, string3=string3, string4=string4)

    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 3.5 RECIBIR Y GUARDAR DATOS RECIBIDOS DESDE EL FORMULARIO
        usuario = request.form['usuario']
        contrasena = request.form['contraseña']

        # 3.6 CONVERSIÓN DE DATOS RECIBIDOS DESDE EL FORMULARIO A TIPO STRING
        usuario = str(usuario)
        contrasena = str(contrasena)

        # 3.7 CREACIÓN USUARIO 1
        user1 = 'juan'
        c_user1 = 'admin'
        # 3.8 CREACIIÓN USUARIO 2
        user2 = 'pepe'
        c_user2 = 'user'

        # 3.9 ESTRUCTURA CONDICIONAL IF
        if usuario == user1 and contrasena == c_user1:
            string = 'Bienvenido Administrador'
            return render_template('ejercicio2.html', usuario=user1, string=string)
        if usuario == user2 and contrasena == c_user2:
            string = 'Bienvenido Usuario'
            return render_template('ejercicio2.html', usuario=user2, string=string)
        else:
            string = 'Usuario o contraseña incorrectos'
            return render_template('ejercicio2.html', string=string)

    return render_template('ejercicio2.html')
# 4.0 EJECUCIÓN DE APLICACIÓN
if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request
from entidades.sorteo import Sorteo
from random import randint
#importamos flask y render_template para poder usarlo en nuestra aplicacion, 
# tambien importamos la clase sorteo para poder crear un objeto de esta clase
#que contenga las caracteristicas del sorteo, como el premio total y los numeros ganadores
#importamos randint para generar numeros aleatorios para el sorteo

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    premio = request.form.get('premio')
    n1 = request.form.get('n1')
    n2 = request.form.get('n2')
    n3 = request.form.get('n3')
    
    if not all([premio, n1, n2, n3]):
        return render_template('index.html', message="Por favor, ingresa todos los campos.")
    
    premio = int(premio)
    n1 = int(n1)
    n2 = int(n2)
    n3 = int(n3)
    
    if n1 == sorteo.primer_num:
        prize = premio * 1
        message = f"Ganaste el 100%!!!!! Premio: {prize}"
        return render_template('ganador.html', message=message, prize=prize)
    elif n2 == sorteo.segundo_num:
        prize = premio * 0.5
        message = f"Ganaste el 50%!!!!! Premio: {prize}"
        return render_template('ganador.html', message=message, prize=prize)
    elif n3 == sorteo.tercer_num:
        prize = premio * 0.25
        message = f"Ganaste el 25%!!!!! Premio: {prize}"
        return render_template('ganador.html', message=message, prize=prize)
    else:
        message = "No ganaste nada."
        return render_template('index.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)
#creamos una ruta para la pagina principal, que renderiza el template index.html
#y finalmente ejecutamos la aplicacion en modo debug para poder ver los cambios en tiempo real


sorteo = Sorteo(50000,8, 27, 52)
premio_1 =randint(1,100)
premio_2 =randint(1,100)
premio_3 =randint(1,100)
premio_total = sorteo.premio_total = 50000
primer_num = sorteo.primer_num = premio_1
segundo_num = sorteo.segundo_num = premio_2
tercer_num = sorteo.tercer_num = premio_3
#creamos un objeto de la clase sorteo con los valores del premio total y los numeros ganadores
if primer_num == premio_1:
    print("Ganaste el 100%!!!!!")
    premio_total * 100
elif segundo_num == premio_2:
    print("Ganaste el 50% !!!!!")
    premio_total * 50
elif tercer_num == premio_3:
    print("Ganaste el 25%!!!!!")
    premio_total * 25
#comparamos los numeros ganadores con los numeros ingresados por el usuario,
#si los numeros coinciden pos sera ganador, si no, se le dira que no gano nada
#aparte que si ganana por el segundo o tercer numero el porcentaje del premio total sera menor  

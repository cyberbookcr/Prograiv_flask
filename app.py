# Laboratorio S08
from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return '<h1>Cambio del título de la página Principal</h1><p>Laboratorio S07b - Programación IV</p>'

@app.route('/acerca')
def acerca():
     return '<h1>Acerca del estudiante</h1>' \
            '<p>Nombre: Pedro Vargas J.</p>' \
            '<p>Esperamos porder hacer una web interactiva y con DB</p>'

@app.route('/contacto')
def contacto():
    return '<h1> Correo institucional </h1> '\
           '<h3>Correo: institución@laupoli.cr.</h3>' 

   
if __name__ == '__main__':
 app.run(debug=True)

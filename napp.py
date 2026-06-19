from flask import Flask, request, jsonify, render_template
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/biblioteca')
def biblio():
    return render_template('biblioteca.html', meuhtml=biblioteca)

@app.route('/api/biblioteca', methods=['GET', 'POST'])
@app.route('/api/biblioteca/<isbn>', methods=['GET', 'DELETE', 'PUT'])
def func_biblioteca(isbn=None): ...

if __name__ == '__main__':
    app.run(debug=True)
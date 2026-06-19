from flask import Flask, request
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Hello, World!"

@app.route('/biblioteca', methods=['GET'])
def listar_livros():
    return biblioteca

@app.route('/biblioteca/<isbn>')
def pesquisar(isbn=None):
    if isbn:
        resultados = [l for l in biblioteca if isbn == l['isbn']]
        if resultados:
            return resultados
        else:
            return "Nenhum livro encontrado"
    else:
        return "Solicitação Inválida"


@app.route('/biblioteca/create', methods=['POST'])
def criar_livro():
    novo_livro = request.get_json()
    biblioteca.append(novo_livro)
    dados.salvar_no_arquivo(biblioteca)
    return "Livro salvo", 201


@app.route('/biblioteca/delete/<isbn>', methods=['DELETE'])
def deletar_livro(isbn=None):
    if isbn:
        for l in biblioteca:
            if isbn == l['isbn']:
                biblioteca.remove(l)
                dados.salvar_no_arquivo(biblioteca)
                return "livro apagado"
        else:
            return "Nenhum livro encontrado"
    else:
        return "Solicitação Inválida"



@app.route('/biblioteca/update/<isbn>', methods=['PUT'])
def atualizar_livro(isbn=None):
    if isbn:
        dados_atualizados = request.get_json()
        for l in biblioteca:
            if isbn == l['isbn']:
                for key,value in dados_atualizados.items():
                    l[key] = value
            
                dados.salvar_no_arquivo(biblioteca)
                return "Livro atualizado com sucesso", 200
                
        return "Nenhum livro encontrado", 404
    else:
        return "Solicitação Inválida", 400
if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, request
import dados

app = Flask(__name__)

biblioteca = dados.carregar_do_arquivo()

@app.route('/')
def home():
    return "Hello, World!"


@app.route('/biblioteca', methods=['GET', 'POST'])
@app.route('/biblioteca/<isbn>', methods=['GET', 'PUT', 'DELETE'])
def biblioteca_api(isbn=None):

  
    # GET -> LISTAR / PESQUISAR

    if request.method == 'GET':

        # PESQUISAR LIVRO POR ISBN
        if isbn:

            resultados = [l for l in biblioteca if l['isbn'] == isbn]

            if resultados:
                return resultados
            else:
                return "Nenhum livro encontrado", 404

        # LISTAR TODOS OS LIVROS
        return biblioteca


   
    # POST -> CRIAR LIVRO
 
    elif request.method == 'POST':

        novo_livro = request.get_json()

        biblioteca.append(novo_livro)

        dados.salvar_no_arquivo(biblioteca)

        return "Livro salvo", 201


    # PUT -> ATUALIZAR LIVRO

    elif request.method == 'PUT':

        if isbn:

            dados_atualizados = request.get_json()

            for l in biblioteca:

                if l['isbn'] == isbn:

                    for key, value in dados_atualizados.items():
                        l[key] = value

                    dados.salvar_no_arquivo(biblioteca)

                    return "Livro atualizado com sucesso", 200

            return "Nenhum livro encontrado", 404

        return "Solicitação inválida", 400


  
    # DELETE -> DELETAR LIVRO

    elif request.method == 'DELETE':

        if isbn:

            for l in biblioteca:

                if l['isbn'] == isbn:

                    biblioteca.remove(l)

                    dados.salvar_no_arquivo(biblioteca)

                    return "Livro apagado", 200

            return "Nenhum livro encontrado", 404

        return "Solicitação inválida", 400


if __name__ == '__main__':
    app.run(debug=True)
# 1. Objetivo - Criar uma api que disponibiliza a consulta, criação, edição e exclusão de livros
# 2. URL base - Localhost.com - localhost.com
# 3. Endpoints -  verbos/funcionalidades
# GET LOCALHOST/LIVROS
# GET LOCALHOST/LIVROS/ID
# PUT LOCALHOST/LIVROS/ID - PARA MODIFICAS
# POST LOCALHOST/LIVROS - CRIAR NOVOS LIVROS
# DELETE LOCALHOST/LIVROS - EXCLUIR O LIVRO
# 4. Quais recursos - Livros


from flask import Flask, jsonify, request


app = Flask(__name__)

livros = [
    {
        'id': 1,
        'título': 'Setes maridos de Evelyn Hugo',
        'Autor': 'Taylor Jenkins Reid' 
    },
    {
        'id': 2,
        'título': 'O Pequeno Príncipe',
        'Autor': 'Antoine de Saint-Exupéry'
    },
    {
        'id': 3,
        'título': 'Dom Quixote',
        'Autor': 'Miguel de Cervantes'
    }
]


#Consultar(todos)
@app.route('/livros',methods=['GET']) #methods bloqueia as outras requesições alem da especificada
def obter_livros():
    return jsonify(livros)
#Consultar(id)
@app.route('/livros/<int:id>', methods=['GET'])
def obter_livros_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)
#editar
@app.route('/livros/<int:id>', methods=['PUT'])
def editar_livro_id(id):
    livro_alterado = request.get_json() #retorna as informações enviadas do usuario
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])
#Criar
@app.route('/livros',methods=['POST'])
def criar_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)

    return jsonify(livros)

#EXCLUIR
@app.route('/livros/<int:id>', methods=['DELETE'])
def excluir_livro(id):
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
         del livros[indice]

    return jsonify(livros)



app.run(port=5000,host='localhost',debug=True)
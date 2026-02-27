# Importa a classe Flask da biblioteca flask
# Sem essa linha, o Python não sabe o que é "Flask"
from flask import Flask, render_template

# Cria a instância da aplicação Flask
# __name__ é uma variável especial do Python que contém o nome do módulo atual
# O Flask usa isso para saber onde procurar os templates e arquivos estáticos
app = Flask(__name__)


# O decorador @app.route define qual URL aciona esta função
# '/' é a rota raiz — o endereço principal do site (ex: http://localhost:5000/)
@app.route('/')
def inicio():
    # Esta função retorna o que o navegador vai receber como resposta
    # Por enquanto, retornamos uma string HTML simples
    return  render_template('index.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/sobre/fatec')
def sobre_fatec():
    return '<h1 style="color:purple">Página em flask!</h1><p>Desenvolvido na <b>Fatec</b>.</p>' 


#colocar o nome da cor na "<cor1>", o "f" é para colocar variaveis
@app.route('/cor/<cor1>/<cor2>')
def exibe_cor2(cor1, cor2):
    return f'<h1 style="color:{cor1}"> a cor escolhida foi: {cor1} e <b style="color:{cor2}"> a cor escolhida foi: {cor2} </b></h>'


@app.route('/bootstrap')
def bootstrap():
    return render_template('bootstrap.html')


# Bloco de execução: só roda quando o arquivo é executado diretamente
if __name__ == '__main__':
    # debug=True ativa o recarregamento automático ao salvar o arquivo
    # NUNCA use debug=True em produção (servidor público)
    app.run(debug=True)
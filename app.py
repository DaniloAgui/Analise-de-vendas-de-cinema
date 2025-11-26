from flask import Flask, render_template, request, redirect, url_for
from models import Filme, DIAS_PERIODO
from core import gerar_grafico, calcular_estatisticas

app = Flask(__name__)

filmes = []   # memória temporária

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        filmes.append(Filme(nome))
        return redirect(url_for('vendas', id=len(filmes)-1))
    return render_template('cadastro.html')

@app.route('/vendas/<int:id>', methods=['GET', 'POST'])
def vendas(id):
    filme = filmes[id]

    if request.method == 'POST':
        vendas = []
        for i in range(DIAS_PERIODO):
            vendas.append(int(request.form[f"dia{i}"]))
        filme.registrar_vendas(vendas)
        return redirect(url_for('resultado'))
    
    return render_template('vendas.html', filme=filme, dias=DIAS_PERIODO)

@app.route('/resultado')
def resultado():
    if not filmes:
        return redirect(url_for('home'))

    stats = calcular_estatisticas(filmes)
    gerar_grafico(filmes)

    return render_template('resultado.html', filmes=filmes, stats=stats)
    

if __name__ == '__main__':
    app.run(debug=True)

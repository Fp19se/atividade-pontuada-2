from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return { 'anoAtual': datetime.now().year}

@app.route('/contato')
def contato():
    return render_template('contato.html')

@app.route('/equipe')
def equipe():
    return render_template('equipe.html')

@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html')

if __name__ == '__main__':
    app.run(debug=True)
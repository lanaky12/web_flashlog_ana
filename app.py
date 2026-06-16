from flask import Flask, render_template, request, flash
from flask_login import UserMixin, login_required, login_user, logout_user, current_user, LoginManager
from sqlalchemy import select, DateTime
from database import db_session, Funcionario
from api_routes import routes

app = Flask(__name__)
app.config['SECRET_KEY'] = '12345'


login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    user = select(Funcionario).where(Funcionario.id == int(user_id))
    resultado = db_session.execute(user).scalar_one_or_none()
    return resultado
@app.route('/')
def home():
    return render_template("home.html")

@app.route('/encomendas')
def encomendas():
    return render_template("encomendas.html")

@app.route('/clientes')
def clientes():
    return render_template("clientes.html")

@app.route('/movimentacoes')
def movimentacoes():
    return render_template("movimentaçoes.html")

@app.route('/funcionarios')
def funcionarios():
    return render_template("funcionarios.html")
@app.route('/locais')
def locais():
    return render_template("locais.html")

@app.route('/cad_cliente')
def cad_cliente():
    return render_template("cad_cliente.html")
@app.route('/cad_locais')
def cad_locais():
    return render_template("cad_locais.html")

@app.route('/cad_encomendas')
def cad_encomendas():
    return render_template("cad_encomendas.html")
@app.route('/cad_movimentacoes')
def cad_movimentacao():
    return render_template("cad_movimentacao.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('form-email')
        senha = request.form.get('form-senha')
        '''verificação usando not
        if not email or not senha:
            flash('Email e senha obrigatório!', 'danger')
            return render_template('login.html') 
        '''
        if email and senha:
            verificar_email = select(Usuario).where(Usuario.email == email)
            resultado_email = db_session.execute(verificar_email).scalar_one_or_none()
            if resultado_email:
                # se encontrado na base de dados
                if resultado_email.check_password(senha):
                    # login correto
                    login_user(resultado_email)
                    flash(f'logado com sucesso', 'success')
                    return redirect(url_for('home'))
                else:
                    # login incorreto
                    flash('Senha incorreta', 'danger')
                    return render_template("login.html")
            else:
                # se não encontrado na base
                flash(f'email não encontrado!', 'danger')
                return render_template("login.html")
    return render_template("login.html")
@app.route('/logout')
def logout():
    logout_user()
    flash('logout realizado com sucesso', 'success')
    return render_template('home.html')
@app.route('/Cadastrar', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        if (request.form['form-nome'] and request.form['form-email'] and
            request.form['form-senha'] and request.form['form-cpf'] and request.form['form-data_nasc']):
            data_nasc = DateTime.DateTime.strptime(request.form['form-data-nasc'],"%Y-%m-%d")
            cpf = request.form['form-cpf']
            nome = request.form['form-nome']
            email = request.form['form-email']
            senha = request.form['form-senha']
            user_email = select(Funcionario).where(Funcionario.email == email)
            user_email = db_session.execute(user_email).scalars().one_or_none()
            if user_email:
                flash("Usuário já existe", 'alert-danger')
            else:
                funcionario = Funcionario(nome=nome,cpf=cpf,email=email,senha=senha,data_nascimento=data_nasc)
                Funionario.set_password(senha)
                db_session.add(funcionario)
                db_session.commit()
                db_session.close()
        else:
            flash("Preencha todos os campos", 'alert-danger')
        return redirect(url_for('login'))
    return render_template("cadastro.html")

if __name__ == '__main__':
    app.run(debug=True, port=5001)

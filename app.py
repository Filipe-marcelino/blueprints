# app.py (ou routes.py, conforme estrutura do projeto)
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user, login_user, LoginManager, logout_user
from models import User, Livro, session, Base, engine
from werkzeug.security import generate_password_hash, check_password_hash
from blueprints.users.users import usuarios_bp


app = Flask(__name__)
app.register_blueprint(usuarios_bp)
app.secret_key = 'segredo123'

login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    with session.begin():
        user_data = session.query(User).where(User.id == user_id).first()        
        session.close()    
    if user_data:
        return user_data
    return None


@app.route('/')
def index():
    return render_template('index.html')



@app.route('/livros')
@login_required
def listar_livros():
    
    with session.begin():
        user = session.query(User).where(User.email == current_user.email).first()        
        livros = user.livros
        session.close()
    return render_template('livros.html', livros=livros)

@app.route('/livros/novo', methods=['GET', 'POST'])
@login_required
def novo_livro():
    if request.method == 'POST':
        titulo = request.form['titulo']        
        ano = request.form['ano']

        with session.begin():
            # TODO - HERE
            livro = Livro(titulo=titulo, ano=ano, autor_id=current_user.id)
            session.add(livro)
            user = session.query(User).where(User.id == current_user.id).first()
            user.livros.append(livro)
            session.commit()
            session.close()
            flash('Livro adicionado com sucesso!', 'success')
            return redirect(url_for('listar_livros'))
    
    return render_template('livro_form.html', action='Adicionar')


@app.route('/livros/excluir/<int:id>', methods=['POST'])
@login_required
def excluir_livro(id):
    
    with session.begin():
    
        livro = session.query(Livro).where(Livro.id == id).first()
        session.delete(livro)     
        session.commit()       
        session.close()
    return redirect(url_for('listar_livros'))


if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    app.run(debug=True)
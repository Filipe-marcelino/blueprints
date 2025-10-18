from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
from flask_login import login_required, current_user, login_user, LoginManager, logout_user
from models import User, Livro, session, Base, engine
from werkzeug.security import generate_password_hash, check_password_hash

usuarios_bp = Blueprint('users',__name__,template_folder='templates')

@usuarios_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email'].strip()
        password = request.form['senha'].strip()

        with session.begin():

            # Verifica se o usuário já existe
            if session.query(User).where(User.email == email).first():
                flash('Nome de usuário já está em uso.', 'warning')
                return redirect(url_for('users.register'))

            # Cria novo usuário
            hashed_password = generate_password_hash(password)
            novo_user = User(email=email, password=hashed_password)

            session.add(novo_user)
            session.commit()
            session.close()

            flash('Cadastro realizado com sucesso! Faça login.', 'success')
            return redirect(url_for('users.login'))
    
    return render_template('register.html')

@usuarios_bp.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip()
        password = request.form['senha'].strip()

        with session.begin():

            user = session.query(User).where(User.email == email).first()
            session.close()

            if user and check_password_hash(user.password, password):
                login_user(user)
                flash('Login realizado com sucesso!', 'success')
                return redirect(url_for('livros.listar_livros'))
            else:
                flash('Usuário ou senha incorretos.', 'danger')
                return redirect(url_for('users.login'))
    
    return render_template('login.html')

@usuarios_bp.route('/profile')
@login_required
def profile():
    # Aqui, futuramente, o aluno pode adicionar relacionamento com posts, tarefas etc.
    return render_template('profile.html', user=current_user)

@usuarios_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))
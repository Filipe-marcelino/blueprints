# app.py (ou routes.py, conforme estrutura do projeto)
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user, login_user, LoginManager, logout_user
from models import User, Livro, session, Base, engine
from werkzeug.security import generate_password_hash, check_password_hash
from blueprints.users.users import usuarios_bp
from blueprints.livros.livros import livros_bp


app = Flask(__name__)
app.register_blueprint(usuarios_bp)
app.register_blueprint(livros_bp)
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

if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    app.run(debug=True)
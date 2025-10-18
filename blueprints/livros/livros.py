from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
from flask_login import login_required, current_user, login_user, LoginManager, logout_user
from models import User, Livro, session, Base, engine

livros_bp = Blueprint('livros',__name__,template_folder='templates')

@livros_bp.route('/livros')
@login_required
def listar_livros():
    
    with session.begin():
        user = session.query(User).where(User.email == current_user.email).first()        
        livros = user.livros
        session.close()
    return render_template('livros.html', livros=livros)

@livros_bp.route('/livros/novo', methods=['GET', 'POST'])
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
            return redirect(url_for('livros.listar_livros'))
    
    return render_template('livro_form.html', action='Adicionar')


@livros_bp.route('/livros/excluir/<int:id>', methods=['POST'])
@login_required
def excluir_livro(id):
    
    with session.begin():
    
        livro = session.query(Livro).where(Livro.id == id).first()
        session.delete(livro)     
        session.commit()       
        session.close()
    return redirect(url_for('livros.listar_livros'))
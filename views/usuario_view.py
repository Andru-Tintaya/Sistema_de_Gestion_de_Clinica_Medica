from flask import render_template

def login():
    return render_template('usuario/login.html')

def list(usuarios):
    return render_template('usuario/index.html', usuarios=usuarios)

def create():
    return render_template('usuario/create.html')

def edit(usuario):
    return render_template('usuario/edit.html', usuario=usuario)
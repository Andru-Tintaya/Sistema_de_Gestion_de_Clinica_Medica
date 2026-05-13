from flask import Flask, request, redirect, url_for, session
from database import db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///clinica.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "clave_secreta_clinica_123"

db.init_app(app)

from controllers import usuario_controller, medico_controller, paciente_controller, consulta_controller

app.register_blueprint(usuario_controller.usuario_bp)
app.register_blueprint(medico_controller.medico_bp)
app.register_blueprint(paciente_controller.paciente_bp)
app.register_blueprint(consulta_controller.consulta_bp)

@app.context_processor
def inject_active_path():
    def is_active(path):
        return 'active' if request.path == path else ''
    return dict(is_active=is_active)

@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('consulta.index'))
    return redirect(url_for('usuario.login'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        from models.usuario_model import Usuario
        if not Usuario.get_by_username("admin"):
            admin_default = Usuario("Administrador Base", "admin", "admin123", "admin")
            admin_default.save()
    app.run(debug=True)
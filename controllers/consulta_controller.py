from flask import request, redirect, url_for, Blueprint, session
from models.consulta_model import Consulta
from models.medico_model import Medico
from models.paciente_model import Paciente
from views import consulta_view
from datetime import datetime

consulta_bp = Blueprint('consulta', __name__, url_prefix="/consultas")

@consulta_bp.before_request
def check_session():
    if 'user_id' not in session:
        return redirect(url_for('usuario.login'))

@consulta_bp.route("/")
def index():
    fecha_filtro = request.args.get('fecha', '')
    if fecha_filtro:
        try:
            val_fecha = datetime.strptime(fecha_filtro, '%Y-%m-%d').date()
            consultas = Consulta.get_by_fecha(val_fecha)
        except ValueError:
            consultas = Consulta.get_all()
    else:
        consultas = Consulta.get_all()
    return consulta_view.list(consultas, fecha_filtro)

@consulta_bp.route("/create", methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        id_medico = int(request.form['id_medico'])
        id_paciente = int(request.form['id_paciente'])
        diagnostico = request.form['diagnostico']
        tratamiento = request.form['tratamiento']
        fecha_str = request.form['fecha']
        fecha = datetime.strptime(fecha_str, '%Y-%m-%dT%H:%M') if fecha_str else datetime.utcnow()
        
        consulta = Consulta(fecha, diagnostico, tratamiento, id_medico, id_paciente)
        consulta.save()
        return redirect(url_for('consulta.index'))
        
    medicos = Medico.get_all()
    pacientes = Paciente.get_all()
    return consulta_view.create(medicos, pacientes)

@consulta_bp.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    consulta = Consulta.get_by_id(id)
    if request.method == 'POST':
        id_medico = int(request.form['id_medico'])
        id_paciente = int(request.form['id_paciente'])
        diagnostico = request.form['diagnostico']
        tratamiento = request.form['tratamiento']
        fecha_str = request.form['fecha']
        fecha = datetime.strptime(fecha_str, '%Y-%m-%dT%H:%M') if fecha_str else consulta.fecha

        consulta.update(fecha=fecha, diagnostico=diagnostico, tratamiento=tratamiento, id_medico=id_medico, id_paciente=id_paciente)
        return redirect(url_for('consulta.index'))
        
    medicos = Medico.get_all()
    pacientes = Paciente.get_all()
    return consulta_view.edit(consulta, medicos, pacientes)

@consulta_bp.route("/delete/<int:id>")
def delete(id):
    if session.get('user_rol') not in ['admin', 'recepcion']:
        return redirect(url_for('consulta.index'))
    consulta = Consulta.get_by_id(id)
    if consulta:
        consulta.delete()
    return redirect(url_for('consulta.index'))
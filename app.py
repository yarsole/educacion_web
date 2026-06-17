from flask import Flask, render_template, request, redirect, url_for, flash
from database import alumnos_col, maestros_col, materias_col
from bson.objectid import ObjectId
import os

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY", "dev_key_turquesa_998877")

# --- RUTA PRINCIPAL ---
@app.route('/')
def index():
    return redirect(url_for('alumnos'))

# --- MÓDULO DE ALUMNOS ---
@app.route('/alumnos', methods=['GET', 'POST'])
def alumnos():
    if request.method == 'POST':
        matricula = request.form.get('matricula', '').strip().upper()
        nombres = request.form.get('nombres', '').strip()
        apellidos = request.form.get('apellidos', '').strip()
        correo = request.form.get('correo', '').strip()
        fecha_nacimiento = request.form.get('fecha_nacimiento', '').strip()

        if not all([matricula, nombres, apellidos, correo, fecha_nacimiento]):
            flash('Todos los campos son obligatorios.', 'danger')
        else:
            try:
                alumnos_col.insert_one({
                    "matricula": matricula,
                    "nombres": nombres,
                    "apellidos": apellidos,
                    "correo": correo,
                    "fecha_nacimiento": fecha_nacimiento
                })
                flash('Alumno registrado exitosamente.', 'success')
            except Exception:
                flash('La matrícula ya se encuentra registrada.', 'danger')
        return redirect(url_for('alumnos'))

    lista_alumnos = list(alumnos_col.find())
    return render_template('alumnos.html', alumnos=lista_alumnos)

@app.route('/alumnos/editar/<id>', methods=['POST'])
def editar_alumno(id):
    nombres = request.form.get('nombres', '').strip()
    apellidos = request.form.get('apellidos', '').strip()
    correo = request.form.get('correo', '').strip()
    fecha_nacimiento = request.form.get('fecha_nacimiento', '').strip()

    if not all([nombres, apellidos, correo, fecha_nacimiento]):
        flash('Campos vacíos no permitidos.', 'danger')
    else:
        alumnos_col.update_one(
            {"_id": ObjectId(id)},
            {"$set": {"nombres": nombres, "apellidos": apellidos, "correo": correo, "fecha_nacimiento": fecha_nacimiento}}
        )
        flash('Datos del alumno actualizados.', 'success')
    return redirect(url_for('alumnos'))

@app.route('/alumnos/eliminar/<id>')
def eliminar_alumno(id):
    alumnos_col.delete_one({"_id": ObjectId(id)})
    flash('Alumno eliminado correctamente.', 'warning')
    return redirect(url_for('alumnos'))


# --- MÓDULO DE MAESTROS ---
@app.route('/maestros', methods=['GET', 'POST'])
def maestros():
    if request.method == 'POST':
        num_empleado = request.form.get('num_empleado', '').strip().upper()
        nombre_completo = request.form.get('nombre_completo', '').strip()
        especialidad = request.form.get('especialidad', '').strip()
        telefono = request.form.get('telefono', '').strip()
        turno = request.form.get('turno', '').strip()

        if not all([num_empleado, nombre_completo, especialidad, telefono, turno]):
            flash('Todos los campos son obligatorios.', 'danger')
        else:
            try:
                maestros_col.insert_one({
                    "num_empleado": num_empleado,
                    "nombre_completo": nombre_completo,
                    "especialidad": especialidad,
                    "telefono": telefono,
                    "turno": turno
                })
                flash('Maestro registrado exitosamente.', 'success')
            except Exception:
                flash('El número de empleado ya existe.', 'danger')
        return redirect(url_for('maestros'))

    lista_maestros = list(maestros_col.find())
    return render_template('maestros.html', maestros=lista_maestros)

@app.route('/maestros/editar/<id>', methods=['POST'])
def editar_maestro(id):
    nombre_completo = request.form.get('nombre_completo', '').strip()
    especialidad = request.form.get('especialidad', '').strip()
    telefono = request.form.get('telefono', '').strip()
    turno = request.form.get('turno', '').strip()

    if not all([nombre_completo, especialidad, telefono, turno]):
        flash('Campos inválidos.', 'danger')
    else:
        maestros_col.update_one(
            {"_id": ObjectId(id)},
            {"$set": {"nombre_completo": nombre_completo, "especialidad": especialidad, "telefono": telefono, "turno": turno}}
        )
        flash('Docente modificado correctamente.', 'success')
    return redirect(url_for('maestros'))

@app.route('/maestros/eliminar/<id>')
def eliminar_maestro(id):
    maestros_col.delete_one({"_id": ObjectId(id)})
    flash('Registro del maestro eliminado.', 'warning')
    return redirect(url_for('maestros'))


# --- MÓDULO DE MATERIAS ---
@app.route('/materias', methods=['GET', 'POST'])
def materias():
    if request.method == 'POST':
        codigo_materia = request.form.get('codigo_materia', '').strip().upper()
        nombre_asignatura = request.form.get('nombre_asignatura', '').strip()
        horas_semanales = request.form.get('horas_semanales', '').strip()
        creditos = request.form.get('creditos', '').strip()

        if not all([codigo_materia, nombre_asignatura, horas_semanales, creditos]):
            flash('Favor de llenar todos los campos.', 'danger')
        else:
            try:
                materias_col.insert_one({
                    "codigo_materia": codigo_materia,
                    "nombre_asignatura": nombre_asignatura,
                    "horas_semanales": int(horas_semanales),
                    "creditos": int(creditos)
                })
                flash('Asignatura añadida con éxito.', 'success')
            except Exception:
                flash('El código de materia ya existe.', 'danger')
        return redirect(url_for('materias'))

    lista_materias = list(materias_col.find())
    return render_template('materias.html', materias=lista_materias)

@app.route('/materias/editar/<id>', methods=['POST'])
def editar_materia(id):
    nombre_asignatura = request.form.get('nombre_asignatura', '').strip()
    horas_semanales = request.form.get('horas_semanales', '').strip()
    creditos = request.form.get('creditos', '').strip()

    if not all([nombre_asignatura, horas_semanales, creditos]):
        flash('Error en la edición de datos.', 'danger')
    else:
        materias_col.update_one(
            {"_id": ObjectId(id)},
            {"$set": {"nombre_asignatura": nombre_asignatura, "horas_semanales": int(horas_semanales), "creditos": int(creditos)}}
        )
        flash('Asignatura actualizada.', 'success')
    return redirect(url_for('materias'))

@app.route('/materias/eliminar/<id>')
def eliminar_materia(id):
    materias_col.delete_one({"_id": ObjectId(id)})
    flash('Materia de baja.', 'warning')
    return redirect(url_for('materias'))

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
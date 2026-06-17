from pymongo import MongoClient
import os


MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")

client = MongoClient(MONGO_URI)
db = client['sistema_escolar']

alumnos_col = db['alumnos']
maestros_col = db['maestros']
materias_col = db['materias']

alumnos_col.create_index("matricula", unique=True)
maestros_col.create_index("num_empleado", unique=True)
materias_col.create_index("codigo_materia", unique=True)
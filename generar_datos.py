import random
from faker import Faker
from app.database import SessionLocal, engine
from app import models

# Configuración inicial 'es_ES' le dice a Faker que invente nombres en Español (España/Latino)
fake = Faker('es_ES') 

#Coneccion con la Base de Datos
db = SessionLocal()

print("--- INICIANDO LA GENERACIÓN DE DATOS ---")
print("Creando usuarios falsos...")

#CREAR USUARIOS
for _ in range(20):

    nombre_falso = fake.name()
    email_falso = fake.unique.email()
    
    # Preparamos el usuario para guardar (Modelo User)
    nuevo_usuario = models.User(
        username=nombre_falso,
        email=email_falso,
        balance=random.uniform(1000, 5000000) # Saldo entre 1000 y 5.000.000
    )
    
# Lo agrego a la lista de espera de la base de datos
    db.add(nuevo_usuario)

# Guardo todos los usuarios de golpe
db.commit()



# CREAR TRANSACCIONES (GASTOS)
print("Creando historial de gastos...")

#Categorías para graficos posteriores.
categorias = ['Comida', 'Transporte', 'Alquiler', 'Ocio', 'Salud', 'Suscripciones']

# Obtenemos todos los usuarios que acabamos de crear para sacar sus IDs
usuarios = db.query(models.User).all()

#Crear 500 transacciones
for _ in range(1500):
    # Se elige al azar un usuario
    usuario_random = random.choice(usuarios)
    
    # Se elige al azar categoría 
    categoria_random = random.choice(categorias)
    
    # Una fecha y hora (del último año)
    fecha_random = fake.date_time_between(start_date='-1y', end_date='now')
    
    # 4. Inventamos un monto (dependiendo la categoría, para que sea realista)
    if categoria_random == 'Alquiler':
        monto = random.uniform(250000, 800000)
    elif categoria_random == 'Comida':
        monto = random.uniform(1500, 200000)
    else:
        monto = random.uniform(1000, 65000)
    
    # Preparo la transacción
    nueva_transaccion = models.Transaction(
        sender_id=usuario_random.id,
        receiver_id=0, # 0 significa "Comercio"
        amount=round(monto, 2), # Redondeamos a 2 decimales
        category=categoria_random,
        timestamp=fecha_random
    )
    
    db.add(nueva_transaccion)

# GuardO TRANSX
db.commit()


#Cierre conexion con bbdd
db.close()
print("--- PROCESO TERMINADO ---")
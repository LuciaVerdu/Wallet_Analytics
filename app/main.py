from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, database

# Crear tablas
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Dependencia para conectar a la DB
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"mensaje": "¡Hola! La Billetera Data-Driven está funcionando"}

# Endpoint para crear usuario ---
@app.post("/usuarios/")
def crear_usuario(nombre: str, email: str, db: Session = Depends(get_db)):
    # 1. Verificar si el email ya existe
    usuario_existente = db.query(models.User).filter(models.User.email == email).first()
    if usuario_existente:
        raise HTTPException(status_code=400, detail="Este email ya está registrado")
    
    # 2. Crear el nuevo usuario
    nuevo_usuario = models.User(username=nombre, email=email)
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    
    return {"mensaje": "Usuario creado con éxito", "usuario": nuevo_usuario}

#  Endpoint para registrar un gasto 
@app.post("/transacciones/")
def crear_gasto(usuario_id: int, monto: float, categoria: str, db: Session = Depends(get_db)):
    # 1. Buscamos al usuario que quiere gastar
    usuario = db.query(models.User).filter(models.User.id == usuario_id).first()
    
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # 2. Creamos el registro del gasto
    # receiver_id=0 significa que es un pago a un comercio (no a otra persona)
    nueva_transaccion = models.Transaction(
        sender_id=usuario_id,
        receiver_id=0, 
        amount=monto,
        category=categoria
    )
    
    # 3. Actualizamos el saldo del usuario (restamos el dinero)
    usuario.balance -= monto
    
    # 4. Guardamos todo en la base de datos
    db.add(nueva_transaccion)
    db.commit()
    db.refresh(nueva_transaccion)
    
    return {
        "mensaje": "Gasto registrado exitosamente", 
        "nuevo_saldo": usuario.balance,
        "categoria": categoria
    }
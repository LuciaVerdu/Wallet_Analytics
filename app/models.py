from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

# Base para crear las tablas
Base = declarative_base()

# --- TABLA DE USUARIOS ---
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True) # Nombre único
    email = Column(String, unique=True, index=True)    # Email único
    balance = Column(Float, default=0.0)               # Saldo inicial 0

# --- TABLA DE TRANSACCIONES ---
class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer)   # ID de quien envía
    receiver_id = Column(Integer) # ID de quien recibe
    amount = Column(Float)        # Cuánto dinero
    category = Column(String)     # Para gráficos (ej: Comida, Ocio)
    timestamp = Column(DateTime, default=datetime.now) # Cuándo ocurrió la transaccion
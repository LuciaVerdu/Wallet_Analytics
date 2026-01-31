from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Aquí definimos la ubicación de la base de datos
SQLALCHEMY_DATABASE_URL = "sqlite:///./wallet.db"

# Aquí usamos 'create_engine', por eso necesitamos importarlo arriba
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
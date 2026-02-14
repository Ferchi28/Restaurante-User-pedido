from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Base para los modelos ORM
Base = declarative_base()

# Motor de base de datos SQLite
engine = create_engine('sqlite:///./restaurante.db', connect_args={"check_same_thread": False})

# Sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Modelos ORM
class UsuarioORM(Base):
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    idusuario = Column(String(50), nullable=False, unique=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    fecha_registro = Column(DateTime, default=datetime.utcnow)


class PedidoORM(Base):
    __tablename__ = "pedidos"
    
    id = Column(Integer, primary_key=True, index=True)
    numero_pedido = Column(String(50), nullable=False, unique=True)
    cliente = Column(String(100), nullable=False)
    total = Column(Float, nullable=False)
    estado = Column(String(50), default="pendiente")
    fecha_creacion = Column(DateTime, default=datetime.utcnow)


# Crear las tablas
def init_db():
    Base.metadata.create_all(bind=engine)


# Dependency para obtener la sesión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
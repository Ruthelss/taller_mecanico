from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Cliente(Base):
    __tablename__ = "clientes"
    id_cliente = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    telefono = Column(String(20))
    email = Column(String(100))
    vehiculos = relationship("Vehiculo", back_populates="dueño", cascade="all, delete-orphan")
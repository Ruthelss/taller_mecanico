from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id_vehiculo = Column(Integer, primary_key=True, index=True)
    placa = Column(String(20), nullable=False)
    modelo = Column(String(50))
    nserie = Column(String(50))
    cliente_id = Column(Integer, ForeignKey("clientes.id_cliente", ondelete="CASCADE"))
    dueño = relationship("Cliente", back_populates="vehiculos")
    ordenes = relationship("OrdenServicio", back_populates="vehiculo", cascade="all, delete-orphan")
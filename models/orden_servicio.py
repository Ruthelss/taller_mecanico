from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class OrdenServicio(Base):
    __tablename__ = "orden_servicio"
    id_orden = Column(Integer, primary_key=True, index=True)
    falla = Column(String(255), nullable=False)
    precio = Column(Numeric(10, 2))
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id_vehiculo", ondelete="CASCADE"))
    vehiculo = relationship("Vehiculo", back_populates="ordenes")
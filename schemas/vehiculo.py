from pydantic import BaseModel
from typing import Optional

class VehiculoBase(BaseModel):
    placa: str
    modelo: Optional[str] = None
    nserie: Optional[str] = None

class VehiculoCreate(VehiculoBase): pass

class VehiculoUpdate(BaseModel):
    placa: Optional[str] = None
    modelo: Optional[str] = None
    nserie: Optional[str] = None

class VehiculoOut(VehiculoBase):
    id_vehiculo: int
    cliente_id: int
    class Config: orm_mode = True
    
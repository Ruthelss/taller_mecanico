from pydantic import BaseModel
from typing import Optional

class OrdenBase(BaseModel):
    falla: str
    precio: float

class OrdenCreate(OrdenBase): pass

class OrdenUpdate(BaseModel):
    falla: Optional[str] = None
    precio: Optional[float] = None

class OrdenOut(OrdenBase):
    id_orden: int
    vehiculo_id: int
    class Config: orm_mode = True
from pydantic import BaseModel
from typing import Optional

class ClienteBase(BaseModel):
    nombre: str
    telefono: Optional[str] = None
    email: Optional[str] = None

class ClienteCreate(ClienteBase): pass

class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None

class ClienteOut(ClienteBase):
    id_cliente: int
    class Config: orm_mode = True
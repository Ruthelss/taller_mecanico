from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.cliente import ClienteCreate, ClienteUpdate, ClienteOut
from services.cliente import ClienteService

router = APIRouter()
servicio = ClienteService()

@router.get("/clientes/", response_model=list[ClienteOut], tags=["1. Clientes"])
def obtener_clientes(db: Session = Depends(get_db)):
    return servicio.obtener_todos(db)

@router.get("/clientes/{id_cliente}", response_model=ClienteOut, tags=["1. Clientes"])
def obtener_cliente(id_cliente: int, db: Session = Depends(get_db)):
    return servicio.obtener_por_id(db, id_cliente)

@router.post("/clientes/", response_model=ClienteOut, tags=["1. Clientes"])
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return servicio.registrar(db, cliente)

@router.put("/clientes/{id_cliente}", response_model=ClienteOut, tags=["1. Clientes"])
def actualizar_cliente(id_cliente: int, cliente: ClienteUpdate, db: Session = Depends(get_db)):
    return servicio.actualizar(db, id_cliente, cliente)

@router.delete("/clientes/{id_cliente}", tags=["1. Clientes"])
def eliminar_cliente(id_cliente: int, db: Session = Depends(get_db)):
    return servicio.eliminar(db, id_cliente)
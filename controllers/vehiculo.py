from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.vehiculo import VehiculoCreate, VehiculoUpdate, VehiculoOut
from services.vehiculo import VehiculoService

router = APIRouter()
servicio = VehiculoService()

@router.get("/vehiculos/", response_model=list[VehiculoOut], tags=["2. Vehículos"])
def obtener_vehiculos(db: Session = Depends(get_db)):
    return servicio.obtener_todos(db)

@router.get("/vehiculos/{id_vehiculo}", response_model=VehiculoOut, tags=["2. Vehículos"])
def obtener_vehiculo(id_vehiculo: int, db: Session = Depends(get_db)):
    return servicio.obtener_por_id(db, id_vehiculo)

@router.post("/clientes/{cliente_id}/vehiculos/", response_model=VehiculoOut, tags=["2. Vehículos"])
def crear_vehiculo(cliente_id: int, vehiculo: VehiculoCreate, db: Session = Depends(get_db)):
    return servicio.registrar_para_cliente(db, vehiculo, cliente_id)

@router.put("/vehiculos/{id_vehiculo}", response_model=VehiculoOut, tags=["2. Vehículos"])
def actualizar_vehiculo(id_vehiculo: int, vehiculo: VehiculoUpdate, db: Session = Depends(get_db)):
    return servicio.actualizar(db, id_vehiculo, vehiculo)

@router.delete("/vehiculos/{id_vehiculo}", tags=["2. Vehículos"])
def eliminar_vehiculo(id_vehiculo: int, db: Session = Depends(get_db)):
    return servicio.eliminar(db, id_vehiculo)
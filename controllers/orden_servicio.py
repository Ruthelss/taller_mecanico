from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.orden_servicio import OrdenCreate, OrdenUpdate, OrdenOut
from services.orden_servicio import OrdenService

router = APIRouter()
servicio = OrdenService()

@router.get("/ordenes/", response_model=list[OrdenOut], tags=["3. Órdenes de Servicio"])
def obtener_ordenes(db: Session = Depends(get_db)):
    return servicio.obtener_todas(db)

@router.get("/ordenes/{id_orden}", response_model=OrdenOut, tags=["3. Órdenes de Servicio"])
def obtener_orden(id_orden: int, db: Session = Depends(get_db)):
    return servicio.obtener_por_id(db, id_orden)

@router.post("/vehiculos/{vehiculo_id}/ordenes/", response_model=OrdenOut, tags=["3. Órdenes de Servicio"])
def crear_orden(vehiculo_id: int, orden: OrdenCreate, db: Session = Depends(get_db)):
    return servicio.registrar_para_vehiculo(db, orden, vehiculo_id)

@router.put("/ordenes/{id_orden}", response_model=OrdenOut, tags=["3. Órdenes de Servicio"])
def actualizar_orden(id_orden: int, orden: OrdenUpdate, db: Session = Depends(get_db)):
    return servicio.actualizar(db, id_orden, orden)

@router.delete("/ordenes/{id_orden}", tags=["3. Órdenes de Servicio"])
def eliminar_orden(id_orden: int, db: Session = Depends(get_db)):
    return servicio.eliminar(db, id_orden)
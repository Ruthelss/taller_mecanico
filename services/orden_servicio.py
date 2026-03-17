from sqlalchemy.orm import Session
from fastapi import HTTPException
from schemas.orden_servicio import OrdenCreate, OrdenUpdate
from repositories.orden_servicio import OrdenRepository

repo = OrdenRepository()

class OrdenService:
    def obtener_todas(self, db: Session):
        return repo.get_all(db)

    def obtener_por_id(self, db: Session, id_orden: int):
        orden = repo.get_by_id(db, id_orden)
        if not orden:
            raise HTTPException(status_code=404, detail="Orden no encontrada")
        return orden

    def registrar_para_vehiculo(self, db: Session, orden: OrdenCreate, vehiculo_id: int):
        return repo.create_con_vehiculo(db, orden, vehiculo_id)

    def actualizar(self, db: Session, id_orden: int, orden_update: OrdenUpdate):
        db_orden = self.obtener_por_id(db, id_orden)
        return repo.update(db, db_orden, orden_update)

    def eliminar(self, db: Session, id_orden: int):
        db_orden = self.obtener_por_id(db, id_orden)
        repo.delete(db, db_orden)
        return {"mensaje": "Orden de servicio eliminada exitosamente"}
from sqlalchemy.orm import Session
from models.orden_servicio import OrdenServicio
from schemas.orden_servicio import OrdenCreate, OrdenUpdate

class OrdenRepository:
    def get_all(self, db: Session):
        return db.query(OrdenServicio).all()

    def get_by_id(self, db: Session, id_orden: int):
        return db.query(OrdenServicio).filter(OrdenServicio.id_orden == id_orden).first()

    def create_con_vehiculo(self, db: Session, orden: OrdenCreate, vehiculo_id: int):
        db_orden = OrdenServicio(**orden.dict(), vehiculo_id=vehiculo_id)
        db.add(db_orden)
        db.commit()
        db.refresh(db_orden)
        return db_orden

    def update(self, db: Session, db_orden: OrdenServicio, orden_update: OrdenUpdate):
        for key, value in orden_update.dict(exclude_unset=True).items():
            setattr(db_orden, key, value)
        db.commit()
        db.refresh(db_orden)
        return db_orden

    def delete(self, db: Session, db_orden: OrdenServicio):
        db.delete(db_orden)
        db.commit()
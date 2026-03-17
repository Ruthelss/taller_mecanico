from sqlalchemy.orm import Session
from models.vehiculo import Vehiculo
from schemas.vehiculo import VehiculoCreate, VehiculoUpdate

class VehiculoRepository:
    def get_all(self, db: Session):
        return db.query(Vehiculo).all()

    def get_by_id(self, db: Session, id_vehiculo: int):
        return db.query(Vehiculo).filter(Vehiculo.id_vehiculo == id_vehiculo).first()

    def create_con_cliente(self, db: Session, vehiculo: VehiculoCreate, cliente_id: int):
        db_vehiculo = Vehiculo(**vehiculo.dict(), cliente_id=cliente_id)
        db.add(db_vehiculo)
        db.commit()
        db.refresh(db_vehiculo)
        return db_vehiculo

    def update(self, db: Session, db_vehiculo: Vehiculo, vehiculo_update: VehiculoUpdate):
        for key, value in vehiculo_update.dict(exclude_unset=True).items():
            setattr(db_vehiculo, key, value)
        db.commit()
        db.refresh(db_vehiculo)
        return db_vehiculo

    def delete(self, db: Session, db_vehiculo: Vehiculo):
        db.delete(db_vehiculo)
        db.commit()
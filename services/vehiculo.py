from sqlalchemy.orm import Session
from fastapi import HTTPException
from schemas.vehiculo import VehiculoCreate, VehiculoUpdate
from repositories.vehiculo import VehiculoRepository

repo = VehiculoRepository()

class VehiculoService:
    def obtener_todos(self, db: Session):
        return repo.get_all(db)

    def obtener_por_id(self, db: Session, id_vehiculo: int):
        vehiculo = repo.get_by_id(db, id_vehiculo)
        if not vehiculo:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        return vehiculo

    def registrar_para_cliente(self, db: Session, vehiculo: VehiculoCreate, cliente_id: int):
        return repo.create_con_cliente(db, vehiculo, cliente_id)

    def actualizar(self, db: Session, id_vehiculo: int, vehiculo_update: VehiculoUpdate):
        db_vehiculo = self.obtener_por_id(db, id_vehiculo)
        return repo.update(db, db_vehiculo, vehiculo_update)

    def eliminar(self, db: Session, id_vehiculo: int):
        db_vehiculo = self.obtener_por_id(db, id_vehiculo)
        repo.delete(db, db_vehiculo)
        return {"mensaje": "Vehículo eliminado exitosamente"}
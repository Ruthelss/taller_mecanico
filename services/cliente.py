from sqlalchemy.orm import Session
from fastapi import HTTPException
from schemas.cliente import ClienteCreate, ClienteUpdate
from repositories.cliente import ClienteRepository

repo = ClienteRepository()

class ClienteService:
    def obtener_todos(self, db: Session):
        return repo.get_all(db)

    def obtener_por_id(self, db: Session, id_cliente: int):
        cliente = repo.get_by_id(db, id_cliente)
        if not cliente:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return cliente

    def registrar(self, db: Session, cliente: ClienteCreate):
        return repo.create(db, cliente)

    def actualizar(self, db: Session, id_cliente: int, cliente_update: ClienteUpdate):
        db_cliente = self.obtener_por_id(db, id_cliente)
        return repo.update(db, db_cliente, cliente_update)

    def eliminar(self, db: Session, id_cliente: int):
        db_cliente = self.obtener_por_id(db, id_cliente)
        repo.delete(db, db_cliente)
        return {"mensaje": "Cliente eliminado exitosamente"}
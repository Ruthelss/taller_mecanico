from sqlalchemy.orm import Session
from models.cliente import Cliente
from schemas.cliente import ClienteCreate, ClienteUpdate

class ClienteRepository:
    def get_all(self, db: Session):
        return db.query(Cliente).all()

    def get_by_id(self, db: Session, id_cliente: int):
        return db.query(Cliente).filter(Cliente.id_cliente == id_cliente).first()

    def create(self, db: Session, cliente: ClienteCreate):
        db_cliente = Cliente(**cliente.dict())
        db.add(db_cliente)
        db.commit()
        db.refresh(db_cliente)
        return db_cliente

    def update(self, db: Session, db_cliente: Cliente, cliente_update: ClienteUpdate):
        for key, value in cliente_update.dict(exclude_unset=True).items():
            setattr(db_cliente, key, value)
        db.commit()
        db.refresh(db_cliente)
        return db_cliente

    def delete(self, db: Session, db_cliente: Cliente):
        db.delete(db_cliente)
        db.commit()
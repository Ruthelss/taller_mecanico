from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import urllib.parse

password_segura = urllib.parse.quote_plus("PON_AQUI_TU_CONTRASEÑA")


SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://root:{"123qwe"}@localhost:3306/mecanico_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
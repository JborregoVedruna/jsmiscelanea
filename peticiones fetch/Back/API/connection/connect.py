from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

#Cargamos el .env
load_dotenv()

#Tomamos el string de conexión del .env
DATABASE_URL = os.getenv("DATABASE_URL")

#Creamos la conexión a la base de datos
engine = create_engine(DATABASE_URL)

#Instanciamos una fabrica de sesiones
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

#Define la base declarativa para tus entidades
Base = declarative_base()

#Administrador de sesiones
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
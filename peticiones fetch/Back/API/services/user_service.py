from persistance.repository.user_repository import *
from sqlalchemy.orm import Session
from persistance.model.user_dto import UserDTO
from fastapi import HTTPException

#En estas funciones servicio indicaremos la lógica de la aplicación
def search_all_users(db: Session, skip: int = 0, limit: int = 10):
    return select_users(db, skip=skip, limit=limit)

def search_user_by_id(id: int, db: Session):
    db_user = select_user_by_id(id, db)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_user

def save_user(user: UserDTO, db: Session):
    return insert_user(user, db)

def replace_user(user_id: int, user: UserDTO, db: Session):
    db_user = search_user_by_id(user_id, db)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return update_user(db_user, user, db)

def eliminate_user(user_id: int, db: Session):
    db_user = search_user_by_id(user_id, db)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    delete_user(db_user, db)

from sqlalchemy.orm import Session
from persistance.model.user import User
from persistance.model.user_dto import UserDTO

#En esta función del repositorio indicaremos la query en la base de datos.
def select_users(db: Session, skip: int = 0, limit: int = 10):
    return db.query(User).offset(skip).limit(limit).all()

#En esta función del repositorio indicaremos la query en la base de datos
#filtrando por id.
def select_user_by_id(id: int, db: Session):
    return db.query(User).filter(User.user_id == id).first()

#Una vez recibido el dto del usuario a insertar, creamos un usuario y lo
#insertamos a la bbdd y commiteamos la acción.
def insert_user(user: UserDTO, db: Session):
    db_user = User(username=user.username, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

#Una vez recibido el usuario de la base de datos y el dto por el que
#reemplazarlo, reemplazamos sus atributos y comiteamos la acción.
def update_user(db_user: User, user: UserDTO, db: Session):
    db_user.username = user.username
    db_user.email = user.email
    db.commit()
    db.refresh(db_user)
    return db_user

#Una vez recibido el usuario de la bbdd, procedemos a borrarlo.
def delete_user(user: User, db: Session):
    db.delete(user)
    db.commit()

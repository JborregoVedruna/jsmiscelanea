from fastapi import APIRouter
from services.user_service import *
from persistance.model.user_dto import UserDTO
from sqlalchemy.orm import Session
from fastapi import Depends
from connection.connect import get_db
from fastapi import HTTPException, status

#Instanciamos el router, que nos permitirá añadir endpoints a nuestra api
#Nuestros endpoints empezarán siempre por '/api/v1/users', en el swagger
#Aparecerá como parte de los endpoints de users y si intentas acceder a
#un endpoint que no existe, devolverá la respuesta 404 Not found
user_router = APIRouter(
    prefix="/api/v1/users",
    tags=["users"],
    responses={404: {"message": "Not found"}}
)

# En el endpoint / (En el caso local, http://localhost:8000/api/v1/users/)
# se ejecutará la función show_all_users. Añadiremos un limite y un skip.
@user_router.get("/", response_model=list[UserDTO])
async def show_all_users(db: Session=Depends(get_db), skip: int = 0, limit: int = 10):
    return search_all_users(db, skip=skip, limit=limit)

# En el endpoint / podemos añadir un id (En el caso local, por ejemplo,
# http://localhost:8000/api/v1/users/1) se ejecutará la función 
# show_user_by_id. Ésta tomará como parametro dicho id y lo usará en la 
# función para buscar el usuario con ese id.
@user_router.get("/{id:int}", response_model=UserDTO)
async def show_user_by_id(id: int, db:Session=Depends(get_db)):
    return search_user_by_id(id, db)

# En el endpoint / (En el caso local, http://localhost:8000/api/v1/users/)
# se ejecutará la función add_user si la petición es de tipo post. 
# Añadiremos un usuario a la bbdd.
@user_router.post("/", response_model=UserDTO, status_code=status.HTTP_201_CREATED)
async def add_user(user: UserDTO, db:Session=Depends(get_db)):
    return save_user(user, db)

# En el endpoint / podemos añadir un id (En el caso local, por ejemplo,
# http://localhost:8000/api/v1/users/1) se ejecutará la función 
# edit_user. Ésta tomará como parametro dicho id y lo usará en la 
# función para buscar el usuario con ese id y reemplazarlo por el usuario
# recibido.
@user_router.put("/{user_id:int}", response_model=UserDTO, status_code=status.HTTP_201_CREATED)
async def edit_user(user_id: int, user: UserDTO, db:Session=Depends(get_db)):
    return replace_user(user_id, user, db)

# En el endpoint / podemos añadir un id (En el caso local, por ejemplo,
# http://localhost:8000/api/v1/users/1) se ejecutará la función 
# erase_user. Ésta tomará como parametro dicho id y lo usará en la 
# función para buscar el usuario con ese id y borrarlo de la bbdd.
@user_router.delete("/{user_id:int}", status_code=status.HTTP_204_NO_CONTENT)
async def erase_user(user_id: int, db:Session=Depends(get_db)):
    eliminate_user(user_id, db)

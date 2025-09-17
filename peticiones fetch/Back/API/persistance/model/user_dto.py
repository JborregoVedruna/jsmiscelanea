from pydantic import BaseModel

#Vamos a desarrollar el objeto de transferencia de datos

#Desarrollamos la clase base del DTO, con los atributos comunes
class UserBaseDTO(BaseModel):
    username: str
    email: str

#Desarrollamos la clase DTO para crear un nuevo usuario
# class UserAddDTO(UserBaseDTO):
#     password: str

#Desarrollamos la clase DTO y la configuramos para poder mostrarla en lectura
class UserDTO(UserBaseDTO):
    user_id: int

    class Config:
        orm_mode = True
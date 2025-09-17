from connection.connect import Base
from sqlalchemy import Column, Integer, String

#Modelamos la Entidad
class User(Base):
    #Indicamos el nombre de la tabla en la bbdd
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(20))
    #password = Column(String(20))
    email = Column(String(40))

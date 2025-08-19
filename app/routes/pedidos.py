from fastapi import APIRouter
from config.db import conn
from app.schemas.user import userEntity,usersEntity
from app.models.user_model import UserModel

pedido = APIRouter( prefix="/api/v1", tags=["Pedidos"])

@pedido.get("/pedidos")
def obtener_todos_los_pedidos():
    return usersEntity(conn.db.pedidos.find())

@pedido.get("/pedidos/{id}") 
def obtener_pedido_por_id():
    return {"message": "List of users"}

@pedido.post("/pedidos")
def crear_nuevo_pedido(user: UserModel):
    new_user = dict(user)
    id=conn.local.db.pedidos.insert_one(new_user).inserted_id
    # conn.local.db.usuarios.insert_one(new_user)
    print(new_user)
    return "receive user + " + str(id)

@pedido.put("/pedidos/{id}")
def editar_pedido():
    return {"message": "List of users"}

@pedido.delete("/pedidos/{id}")
def eliminar_pedido():
    return {"message": "List of users"}

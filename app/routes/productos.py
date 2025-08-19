from fastapi import APIRouter
from config.db import conn
from app.schemas.user import userEntity,usersEntity
from app.models.user_model import UserModel

producto = APIRouter( prefix="/api/v1", tags=["Productos"])

@producto.get("/productos")
def obtener_todos_los_productos():
    return usersEntity(conn.db.productos.find())

@producto.get("/productos/{id}") 
def obtener_producto_por_id():
    return {"message": "List of users"}

@producto.post("/productos")
def crear_nuevo_producto(user: UserModel):
    new_user = dict(user)
    id=conn.local.db.productos.insert_one(new_user).inserted_id
    # conn.local.db.productos.insert_one(new_user)
    print(new_user)
    return "receive user + " + str(id)

@producto.put("/productos/{id}")
def editar_producto():
    return {"message": "List of users"}

@producto.delete("/productos/{id}")
def eliminar_producto():
    return {"message": "List of users"}

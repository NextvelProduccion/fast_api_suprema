from fastapi import APIRouter, HTTPException, status
from bson import ObjectId
from config.db import conn
from app.schemas.user import userEntity,usersEntity
from app.models.user_model import UserModel

user = APIRouter( prefix="/api/v1", tags=["Usuarios"])

@user.get("/usuarios")
def obtener_todos_los_usuarios():
    return usersEntity(conn.la_suprema.usuario.find())

@user.get("/usuarios/{id}")
def obtener_usuario_por_id(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")

    doc = conn.la_suprema.usuario.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return userEntity(doc)

@user.post("/usuarios")
def crear_nuevo_usuario(user: UserModel):
    new_user = dict(user)
    id=conn.la_suprema.usuario.insert_one(new_user).inserted_id
    # conn.local.db.usuarios.insert_one(new_user)
    print(new_user)
    return "receive user + " + str(id)

@user.put("/usuarios/{id}")
def editar_usuario():
    return {"message": "List of users"}

@user.delete("/usuarios/{id}")
def eliminar_usuario():
    return {"message": "List of users"}



def userEntity(item) -> dict:
    return {
        "id": str(item["_id"]),
        "nombre": item["nombre"],
        "apellido": item["apellido"],
        "correo": item["correo"],
        "contrasena": item["contrasena"],
        "telefono": item["telefono"],
        "rol_id": item["rol_id"],
        "codigo_acceso": item["codigo_acceso"],
        "estado": item["estado"],
    }


def usersEntity(entity) -> list:
    return [userEntity(item) for item in entity]




from pydantic import BaseModel
from typing import Optional

class UserModel(BaseModel):
    # id: Optional[str] 
    nombre: str
    apellido: str
    correo: str
    contrasena: str
    telefono: str
    rol_id: str
    codigo_acceso: str
    estado: bool





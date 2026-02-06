from pydantic import BaseModel
from typing import Optional


class Usuario(BaseModel):
    id_usuario: int
    nombre: str
    email: str
    telefono: str


class UsuarioCreate(BaseModel):
    nombre: str
    email: str
    telefono: str


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    telefono: Optional[str] = None

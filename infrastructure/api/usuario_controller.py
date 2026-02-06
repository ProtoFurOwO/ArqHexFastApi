from fastapi import APIRouter, HTTPException, status
from typing import List
from domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from application.services.usuario_service import UsuarioService
from infrastructure.adapters.usuario_memory_adapter import UsuarioMemoryAdapter


usuario_router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

_adapter = UsuarioMemoryAdapter()
_service = UsuarioService(_adapter)


@usuario_router.get("/", response_model=List[Usuario])
def get_usuarios():
    return _service.obtener_todos()


@usuario_router.get("/{id_usuario}", response_model=Usuario)
def get_usuario(id_usuario: int):
    usuario = _service.obtener_por_id(id_usuario)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return usuario


@usuario_router.post("/", response_model=Usuario, status_code=status.HTTP_201_CREATED)
def create_usuario(data: UsuarioCreate):
    return _service.crear(data)


@usuario_router.put("/{id_usuario}", response_model=Usuario)
def update_usuario(id_usuario: int, data: UsuarioUpdate):
    usuario = _service.actualizar(id_usuario, data)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return usuario


@usuario_router.delete("/{id_usuario}", status_code=status.HTTP_204_NO_CONTENT)
def delete_usuario(id_usuario: int):
    deleted = _service.eliminar(id_usuario)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return None

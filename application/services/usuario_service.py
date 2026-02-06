from typing import List, Optional
from domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from application.ports.usuario_repository import UsuarioRepository


class UsuarioService:

    def __init__(self, repository: UsuarioRepository):
        self.repository = repository

    def obtener_todos(self) -> List[Usuario]:
        return self.repository.get_all()

    def obtener_por_id(self, id_usuario: int) -> Optional[Usuario]:
        return self.repository.get_by_id(id_usuario)

    def crear(self, data: UsuarioCreate) -> Usuario:
        return self.repository.create(data)

    def actualizar(self, id_usuario: int, data: UsuarioUpdate) -> Optional[Usuario]:
        return self.repository.update(id_usuario, data)

    def eliminar(self, id_usuario: int) -> bool:
        return self.repository.delete(id_usuario)

from typing import List, Optional
from domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from application.ports.usuario_repository import UsuarioRepository


class UsuarioMemoryAdapter(UsuarioRepository):

    def __init__(self):
        self._storage: dict[int, Usuario] = {}
        self._next_id: int = 1

    def get_all(self) -> List[Usuario]:
        return list(self._storage.values())

    def get_by_id(self, id_usuario: int) -> Optional[Usuario]:
        return self._storage.get(id_usuario)

    def create(self, data: UsuarioCreate) -> Usuario:
        usuario = Usuario(
            id_usuario=self._next_id,
            nombre=data.nombre,
            email=data.email,
            telefono=data.telefono
        )
        self._storage[self._next_id] = usuario
        self._next_id += 1
        return usuario

    def update(self, id_usuario: int, data: UsuarioUpdate) -> Optional[Usuario]:
        if id_usuario not in self._storage:
            return None
        usuario = self._storage[id_usuario]
        update_dict = data.model_dump(exclude_unset=True)
        updated = usuario.model_copy(update=update_dict)
        self._storage[id_usuario] = updated
        return updated

    def delete(self, id_usuario: int) -> bool:
        if id_usuario in self._storage:
            del self._storage[id_usuario]
            return True
        return False

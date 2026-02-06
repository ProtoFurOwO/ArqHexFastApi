from abc import ABC, abstractmethod
from typing import List, Optional
from domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate


class UsuarioRepository(ABC):

    @abstractmethod
    def get_all(self) -> List[Usuario]:
        pass

    @abstractmethod
    def get_by_id(self, id_usuario: int) -> Optional[Usuario]:
        pass

    @abstractmethod
    def create(self, data: UsuarioCreate) -> Usuario:
        pass

    @abstractmethod
    def update(self, id_usuario: int, data: UsuarioUpdate) -> Optional[Usuario]:
        pass

    @abstractmethod
    def delete(self, id_usuario: int) -> bool:
        pass

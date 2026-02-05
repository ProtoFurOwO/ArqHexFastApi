from abc import ABC, abstractmethod
from typing import List, Optional
from .usuario import User, UserCreate, UserUpdate, UserStatus


class UserRepository(ABC):
    """
    Puerto de salida (interfaz) para el repositorio de usuarios.
    Define las operaciones que debe implementar cualquier adaptador de persistencia.
    """

    @abstractmethod
    def get_all(self, status: Optional[UserStatus] = None) -> List[User]:
        """Obtiene todos los usuarios, opcionalmente filtrados por status"""
        pass

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Obtiene un usuario por su ID"""
        pass

    @abstractmethod
    def create(self, user_data: UserCreate) -> User:
        """Crea un nuevo usuario"""
        pass

    @abstractmethod
    def update(self, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """Actualiza un usuario existente"""
        pass

    @abstractmethod
    def delete(self, user_id: int) -> bool:
        """Elimina un usuario por su ID"""
        pass

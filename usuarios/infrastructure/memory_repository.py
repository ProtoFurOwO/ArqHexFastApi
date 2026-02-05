from typing import List, Optional
from datetime import datetime
from usuarios.domain.usuario import User, UserCreate, UserUpdate, UserStatus
from usuarios.domain.usuario_repository import UserRepository


class InMemoryUserRepository(UserRepository):
    """
    Adaptador de persistencia en memoria.
    Implementa el puerto UserRepository para almacenar usuarios en memoria.
    """

    def __init__(self):
        self._users: dict[int, User] = {}
        self._next_id: int = 1

    def get_all(self, status: Optional[UserStatus] = None) -> List[User]:
        """Obtiene todos los usuarios, opcionalmente filtrados por status"""
        users = list(self._users.values())
        if status:
            users = [u for u in users if u.status == status]
        return users

    def get_by_id(self, user_id: int) -> Optional[User]:
        """Obtiene un usuario por su ID"""
        return self._users.get(user_id)

    def create(self, user_data: UserCreate) -> User:
        """Crea un nuevo usuario"""
        user = User(
            id=self._next_id,
            username=user_data.username,
            email=user_data.email,
            status=UserStatus.ACTIVE,
            created_at=datetime.now()
        )
        self._users[self._next_id] = user
        self._next_id += 1
        return user

    def update(self, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """Actualiza un usuario existente"""
        if user_id not in self._users:
            return None
        
        user = self._users[user_id]
        update_dict = user_data.model_dump(exclude_unset=True)
        
        updated_user = user.model_copy(update=update_dict)
        self._users[user_id] = updated_user
        return updated_user

    def delete(self, user_id: int) -> bool:
        """Elimina un usuario por su ID"""
        if user_id in self._users:
            del self._users[user_id]
            return True
        return False

from typing import List, Optional
from usuarios.domain.usuario import User, UserCreate, UserUpdate, UserStatus
from usuarios.domain.usuario_repository import UserRepository


class UserService:
    """
    Capa de aplicación - Casos de uso para usuarios.
    Actúa como intermediario entre la infraestructura y el dominio.
    """

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_all_users(self, status: Optional[UserStatus] = None) -> List[User]:
        """Obtiene todos los usuarios"""
        return self.repository.get_all(status)

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Obtiene un usuario por ID"""
        return self.repository.get_by_id(user_id)

    def create_user(self, user_data: UserCreate) -> User:
        """Crea un nuevo usuario"""
        return self.repository.create(user_data)

    def update_user(self, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """Actualiza un usuario"""
        return self.repository.update(user_id, user_data)

    def delete_user(self, user_id: int) -> bool:
        """Elimina un usuario"""
        return self.repository.delete(user_id)

    def deactivate_user(self, user_id: int) -> Optional[User]:
        """Desactiva un usuario"""
        user = self.repository.get_by_id(user_id)
        if user:
            user.deactivate()
            update_data = UserUpdate(status=UserStatus.INACTIVE)
            return self.repository.update(user_id, update_data)
        return None

    def activate_user(self, user_id: int) -> Optional[User]:
        """Activa un usuario"""
        user = self.repository.get_by_id(user_id)
        if user:
            user.activate()
            update_data = UserUpdate(status=UserStatus.ACTIVE)
            return self.repository.update(user_id, update_data)
        return None

    def get_stats(self) -> dict:
        """Obtiene estadísticas de usuarios"""
        all_users = self.repository.get_all()
        active_users = [u for u in all_users if u.is_active()]
        inactive_users = [u for u in all_users if not u.is_active()]
        
        return {
            "total": len(all_users),
            "active": len(active_users),
            "inactive": len(inactive_users)
        }

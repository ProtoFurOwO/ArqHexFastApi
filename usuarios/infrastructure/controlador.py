from fastapi import APIRouter, HTTPException, status, Depends
from typing import List, Optional
from usuarios.domain.usuario import User, UserCreate, UserUpdate, UserStatus
from usuarios.application.servicios import UserService
from usuarios.infrastructure.memory_repository import InMemoryUserRepository


router = APIRouter(prefix="/users", tags=["Users"])

# Repositorio y servicio (singleton para esta instancia)
_repository = InMemoryUserRepository()
_user_service = UserService(_repository)


def get_user_service() -> UserService:
    """Dependency injection para el servicio de usuarios"""
    return _user_service


@router.get("/", response_model=List[User])
def get_users(
    status: Optional[UserStatus] = None,
    service: UserService = Depends(get_user_service)
):
    """
    GET /users - Obtiene todos los usuarios
    Opcional: filtrar por status (active/inactive)
    """
    return service.get_all_users(status)


@router.get("/{user_id}", response_model=User)
def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    """
    GET /users/{id} - Obtiene un usuario por ID
    """
    user = service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con id {user_id} no encontrado"
        )
    return user


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(
    user_data: UserCreate,
    service: UserService = Depends(get_user_service)
):
    """
    POST /users - Crea un nuevo usuario
    """
    return service.create_user(user_data)


@router.put("/{user_id}", response_model=User)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    service: UserService = Depends(get_user_service)
):
    """
    PUT /users/{id} - Actualiza un usuario
    """
    user = service.update_user(user_id, user_data)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con id {user_id} no encontrado"
        )
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    """
    DELETE /users/{id} - Elimina un usuario
    """
    deleted = service.delete_user(user_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con id {user_id} no encontrado"
        )
    return None


@router.post("/{user_id}/deactivate", response_model=User)
def deactivate_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    """
    POST /users/{id}/deactivate - Desactiva un usuario
    """
    user = service.deactivate_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con id {user_id} no encontrado"
        )
    return user


@router.post("/{user_id}/activate", response_model=User)
def activate_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    """
    POST /users/{id}/activate - Activa un usuario
    """
    user = service.activate_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con id {user_id} no encontrado"
        )
    return user

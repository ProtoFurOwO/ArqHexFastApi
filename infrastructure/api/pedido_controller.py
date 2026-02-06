from fastapi import APIRouter, HTTPException, status
from typing import List
from domain.pedido import Pedido, PedidoCreate, PedidoUpdate
from application.services.pedido_service import PedidoService
from infrastructure.adapters.pedido_memory_adapter import PedidoMemoryAdapter


pedido_router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

_adapter = PedidoMemoryAdapter()
_service = PedidoService(_adapter)


@pedido_router.get("/", response_model=List[Pedido])
def get_pedidos():
    return _service.obtener_todos()


@pedido_router.get("/{id_pedido}", response_model=Pedido)
def get_pedido(id_pedido: int):
    pedido = _service.obtener_por_id(id_pedido)
    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pedido no encontrado")
    return pedido


@pedido_router.get("/usuario/{id_usuario}", response_model=List[Pedido])
def get_pedidos_usuario(id_usuario: int):
    return _service.obtener_por_usuario(id_usuario)


@pedido_router.post("/", response_model=Pedido, status_code=status.HTTP_201_CREATED)
def create_pedido(data: PedidoCreate):
    return _service.crear(data)


@pedido_router.put("/{id_pedido}", response_model=Pedido)
def update_pedido(id_pedido: int, data: PedidoUpdate):
    pedido = _service.actualizar(id_pedido, data)
    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pedido no encontrado")
    return pedido


@pedido_router.delete("/{id_pedido}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pedido(id_pedido: int):
    deleted = _service.eliminar(id_pedido)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pedido no encontrado")
    return None

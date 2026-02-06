from typing import List, Optional
from domain.pedido import Pedido, PedidoCreate, PedidoUpdate
from application.ports.pedido_repository import PedidoRepository


class PedidoMemoryAdapter(PedidoRepository):

    def __init__(self):
        self._storage: dict[int, Pedido] = {}
        self._next_id: int = 1

    def get_all(self) -> List[Pedido]:
        return list(self._storage.values())

    def get_by_id(self, id_pedido: int) -> Optional[Pedido]:
        return self._storage.get(id_pedido)

    def get_by_usuario(self, id_usuario: int) -> List[Pedido]:
        return [p for p in self._storage.values() if p.id_usuario == id_usuario]

    def create(self, data: PedidoCreate) -> Pedido:
        pedido = Pedido(
            id_pedido=self._next_id,
            id_usuario=data.id_usuario,
            producto=data.producto,
            cantidad=data.cantidad
        )
        self._storage[self._next_id] = pedido
        self._next_id += 1
        return pedido

    def update(self, id_pedido: int, data: PedidoUpdate) -> Optional[Pedido]:
        if id_pedido not in self._storage:
            return None
        pedido = self._storage[id_pedido]
        update_dict = data.model_dump(exclude_unset=True)
        updated = pedido.model_copy(update=update_dict)
        self._storage[id_pedido] = updated
        return updated

    def delete(self, id_pedido: int) -> bool:
        if id_pedido in self._storage:
            del self._storage[id_pedido]
            return True
        return False

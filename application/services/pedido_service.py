from typing import List, Optional
from domain.pedido import Pedido, PedidoCreate, PedidoUpdate
from application.ports.pedido_repository import PedidoRepository


class PedidoService:

    def __init__(self, repository: PedidoRepository):
        self.repository = repository

    def obtener_todos(self) -> List[Pedido]:
        return self.repository.get_all()

    def obtener_por_id(self, id_pedido: int) -> Optional[Pedido]:
        return self.repository.get_by_id(id_pedido)

    def obtener_por_usuario(self, id_usuario: int) -> List[Pedido]:
        return self.repository.get_by_usuario(id_usuario)

    def crear(self, data: PedidoCreate) -> Pedido:
        return self.repository.create(data)

    def actualizar(self, id_pedido: int, data: PedidoUpdate) -> Optional[Pedido]:
        return self.repository.update(id_pedido, data)

    def eliminar(self, id_pedido: int) -> bool:
        return self.repository.delete(id_pedido)

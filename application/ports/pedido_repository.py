from abc import ABC, abstractmethod
from typing import List, Optional
from domain.pedido import Pedido, PedidoCreate, PedidoUpdate


class PedidoRepository(ABC):

    @abstractmethod
    def get_all(self) -> List[Pedido]:
        pass

    @abstractmethod
    def get_by_id(self, id_pedido: int) -> Optional[Pedido]:
        pass

    @abstractmethod
    def get_by_usuario(self, id_usuario: int) -> List[Pedido]:
        pass

    @abstractmethod
    def create(self, data: PedidoCreate) -> Pedido:
        pass

    @abstractmethod
    def update(self, id_pedido: int, data: PedidoUpdate) -> Optional[Pedido]:
        pass

    @abstractmethod
    def delete(self, id_pedido: int) -> bool:
        pass

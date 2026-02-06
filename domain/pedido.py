from pydantic import BaseModel
from typing import Optional


class Pedido(BaseModel):
    id_pedido: int
    id_usuario: int
    producto: str
    cantidad: int


class PedidoCreate(BaseModel):
    id_usuario: int
    producto: str
    cantidad: int


class PedidoUpdate(BaseModel):
    producto: Optional[str] = None
    cantidad: Optional[int] = None

from typing import List, Optional
from Pedidos.domain.pedido import Pedido, PedidoCreate, PedidoUpdate
from Pedidos.application.ports.pedido_repository_port import PedidoRepositoryPort


class PedidoService:
    """Servicio de aplicación para pedidos"""
    
    def __init__(self, repository: PedidoRepositoryPort):
        self.repository = repository
    
    def crear_pedido(self, pedido_data: PedidoCreate) -> Pedido:
        """Crear un nuevo pedido"""
        return self.repository.create(pedido_data)
    
    def obtener_pedido(self, pedido_id: int) -> Optional[Pedido]:
        """Obtener un pedido por ID"""
        return self.repository.get_by_id(pedido_id)
    
    def obtener_todos_pedidos(self) -> List[Pedido]:
        """Obtener todos los pedidos"""
        return self.repository.get_all()
    
    def actualizar_pedido(self, pedido_id: int, pedido_data: PedidoUpdate) -> Optional[Pedido]:
        """Actualizar un pedido"""
        return self.repository.update(pedido_id, pedido_data)
    
    def eliminar_pedido(self, pedido_id: int) -> bool:
        """Eliminar un pedido"""
        return self.repository.delete(pedido_id)
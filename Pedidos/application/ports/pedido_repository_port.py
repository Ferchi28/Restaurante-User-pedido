from abc import ABC, abstractmethod
from typing import List, Optional
from Pedidos.domain.pedido import Pedido, PedidoCreate, PedidoUpdate


class PedidoRepositoryPort(ABC):
    """Puerto (interfaz) para el repositorio de pedidos"""
    
    @abstractmethod
    def create(self, pedido: PedidoCreate) -> Pedido:
        """Crear un nuevo pedido"""
        pass
    
    @abstractmethod
    def get_by_id(self, pedido_id: int) -> Optional[Pedido]:
        """Obtener un pedido por ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Pedido]:
        """Obtener todos los pedidos"""
        pass
    
    @abstractmethod
    def update(self, pedido_id: int, pedido: PedidoUpdate) -> Optional[Pedido]:
        """Actualizar un pedido"""
        pass
    
    @abstractmethod
    def delete(self, pedido_id: int) -> bool:
        """Eliminar un pedido"""
        pass
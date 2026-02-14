from typing import List, Optional
from sqlalchemy.orm import Session
from Pedidos.application.ports.pedido_repository_port import PedidoRepositoryPort
from Pedidos.domain.pedido import Pedido, PedidoCreate, PedidoUpdate
from core.config import PedidoORM


class PedidoRepositoryAdapter(PedidoRepositoryPort):
    """Adaptador del repositorio de pedidos usando SQLAlchemy"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, pedido: PedidoCreate) -> Pedido:
        """Crear un nuevo pedido"""
        db_pedido = PedidoORM(**pedido.model_dump())
        self.db.add(db_pedido)
        self.db.commit()
        self.db.refresh(db_pedido)
        return Pedido.model_validate(db_pedido)
    
    def get_by_id(self, pedido_id: int) -> Optional[Pedido]:
        """Obtener un pedido por ID"""
        db_pedido = self.db.query(PedidoORM).filter(PedidoORM.id == pedido_id).first()
        if db_pedido:
            return Pedido.model_validate(db_pedido)
        return None
    
    def get_all(self) -> List[Pedido]:
        """Obtener todos los pedidos"""
        db_pedidos = self.db.query(PedidoORM).all()
        return [Pedido.model_validate(p) for p in db_pedidos]
    
    def update(self, pedido_id: int, pedido: PedidoUpdate) -> Optional[Pedido]:
        """Actualizar un pedido"""
        db_pedido = self.db.query(PedidoORM).filter(PedidoORM.id == pedido_id).first()
        if not db_pedido:
            return None
        
        update_data = pedido.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_pedido, key, value)
        
        self.db.commit()
        self.db.refresh(db_pedido)
        return Pedido.model_validate(db_pedido)
    
    def delete(self, pedido_id: int) -> bool:
        """Eliminar un pedido"""
        db_pedido = self.db.query(PedidoORM).filter(PedidoORM.id == pedido_id).first()
        if not db_pedido:
            return False
        
        self.db.delete(db_pedido)
        self.db.commit()
        return True
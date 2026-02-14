from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Pedido(BaseModel):
    """Entidad de dominio: Pedido"""
    id: Optional[int] = None
    numero_pedido: str = Field(..., min_length=1, max_length=50)
    cliente: str = Field(..., min_length=1, max_length=100)
    total: float = Field(..., gt=0)
    estado: str = Field(default="pendiente", max_length=50)
    fecha_creacion: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class PedidoCreate(BaseModel):
    """DTO para crear un pedido"""
    numero_pedido: str = Field(..., min_length=1, max_length=50)
    cliente: str = Field(..., min_length=1, max_length=100)
    total: float = Field(..., gt=0)
    estado: Optional[str] = Field(default="pendiente", max_length=50)


class PedidoUpdate(BaseModel):
    """DTO para actualizar un pedido"""
    cliente: Optional[str] = Field(None, min_length=1, max_length=100)
    total: Optional[float] = Field(None, gt=0)
    estado: Optional[str] = Field(None, max_length=50)
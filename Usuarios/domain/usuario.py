from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime


class Usuario(BaseModel):
    """Entidad de dominio: Usuario"""
    id: Optional[int] = None
    idusuario: str = Field(..., min_length=3, max_length=50)
    nombre: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    fecha_registro: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UsuarioCreate(BaseModel):
    """DTO para crear un usuario - Mínimo 3 atributos"""
    idusuario: str = Field(..., min_length=3, max_length=50)
    nombre: str = Field(..., min_length=1, max_length=100)
    email: EmailStr


class UsuarioUpdate(BaseModel):
    """DTO para actualizar un usuario"""
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
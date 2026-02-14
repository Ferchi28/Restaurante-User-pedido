from abc import ABC, abstractmethod
from typing import List, Optional
from Usuarios.domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate


class UsuarioRepositoryPort(ABC):
    """Puerto (interfaz) para el repositorio de usuarios"""
    
    @abstractmethod
    def create(self, usuario: UsuarioCreate) -> Usuario:
        """Crear un nuevo usuario"""
        pass
    
    @abstractmethod
    def get_by_id(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener un usuario por ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Usuario]:
        """Obtener todos los usuarios"""
        pass
    
    @abstractmethod
    def update(self, usuario_id: int, usuario: UsuarioUpdate) -> Optional[Usuario]:
        """Actualizar un usuario"""
        pass
    
    @abstractmethod
    def delete(self, usuario_id: int) -> bool:
        """Eliminar un usuario"""
        pass
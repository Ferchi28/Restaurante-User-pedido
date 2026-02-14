from typing import List, Optional
from Usuarios.domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from Usuarios.application.ports.usuario_repository_port import UsuarioRepositoryPort


class UsuarioService:
    """Servicio de aplicación para usuarios"""
    
    def __init__(self, repository: UsuarioRepositoryPort):
        self.repository = repository
    
    def crear_usuario(self, usuario_data: UsuarioCreate) -> Usuario:
        """Crear un nuevo usuario"""
        return self.repository.create(usuario_data)
    
    def obtener_usuario(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener un usuario por ID"""
        return self.repository.get_by_id(usuario_id)
    
    def obtener_todos_usuarios(self) -> List[Usuario]:
        """Obtener todos los usuarios"""
        return self.repository.get_all()
    
    def actualizar_usuario(self, usuario_id: int, usuario_data: UsuarioUpdate) -> Optional[Usuario]:
        """Actualizar un usuario"""
        return self.repository.update(usuario_id, usuario_data)
    
    def eliminar_usuario(self, usuario_id: int) -> bool:
        """Eliminar un usuario"""
        return self.repository.delete(usuario_id)
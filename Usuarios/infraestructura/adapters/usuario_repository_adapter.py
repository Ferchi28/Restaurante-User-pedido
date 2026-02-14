from typing import List, Optional
from sqlalchemy.orm import Session
from Usuarios.application.ports.usuario_repository_port import UsuarioRepositoryPort
from Usuarios.domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from core.config import UsuarioORM


class UsuarioRepositoryAdapter(UsuarioRepositoryPort):
    """Adaptador del repositorio de usuarios usando SQLAlchemy"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, usuario: UsuarioCreate) -> Usuario:
        """Crear un nuevo usuario"""
        db_usuario = UsuarioORM(**usuario.model_dump())
        self.db.add(db_usuario)
        self.db.commit()
        self.db.refresh(db_usuario)
        return Usuario.model_validate(db_usuario)
    
    def get_by_id(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener un usuario por ID"""
        db_usuario = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario_id).first()
        if db_usuario:
            return Usuario.model_validate(db_usuario)
        return None
    
    def get_all(self) -> List[Usuario]:
        """Obtener todos los usuarios"""
        db_usuarios = self.db.query(UsuarioORM).all()
        return [Usuario.model_validate(u) for u in db_usuarios]
    
    def update(self, usuario_id: int, usuario: UsuarioUpdate) -> Optional[Usuario]:
        """Actualizar un usuario"""
        db_usuario = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario_id).first()
        if not db_usuario:
            return None
        
        update_data = usuario.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_usuario, key, value)
        
        self.db.commit()
        self.db.refresh(db_usuario)
        return Usuario.model_validate(db_usuario)
    
    def delete(self, usuario_id: int) -> bool:
        """Eliminar un usuario"""
        db_usuario = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario_id).first()
        if not db_usuario:
            return False
        
        self.db.delete(db_usuario)
        self.db.commit()
        return True
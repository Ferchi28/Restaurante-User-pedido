from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.config import get_db, init_db
from Usuarios.domain.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from Usuarios.infraestructura.adapters.usuario_repository_adapter import UsuarioRepositoryAdapter

app = FastAPI(
    title="API de Usuarios - Restaurante",
    description="API REST para gestión de usuarios - Puerto 8001",
    version="1.0.0"
)

# Inicializar la base de datos
init_db()


@app.get("/")
def root():
    """Endpoint raíz"""
    return {
        "message": "API de Usuarios - Restaurante",
        "version": "1.0.0",
        "puerto": 8001
    }


@app.post("/usuarios/", response_model=Usuario, status_code=201)
def crear_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db)
):
    """Crear un nuevo usuario (mínimo 3 atributos)"""
    try:
        repository = UsuarioRepositoryAdapter(db)
        return repository.create(usuario)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/usuarios/", response_model=List[Usuario])
def obtener_usuarios(db: Session = Depends(get_db)):
    """Consultar información de usuarios"""
    repository = UsuarioRepositoryAdapter(db)
    return repository.get_all()


@app.get("/usuarios/{usuario_id}", response_model=Usuario)
def obtener_usuario(
    usuario_id: int,
    db: Session = Depends(get_db)
):
    """Obtener un usuario por ID"""
    repository = UsuarioRepositoryAdapter(db)
    usuario = repository.get_by_id(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@app.put("/usuarios/{usuario_id}", response_model=Usuario)
def actualizar_usuario(
    usuario_id: int,
    usuario: UsuarioUpdate,
    db: Session = Depends(get_db)
):
    """Modificar nombre o email existente"""
    repository = UsuarioRepositoryAdapter(db)
    usuario_actualizado = repository.update(usuario_id, usuario)
    if not usuario_actualizado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario_actualizado


@app.delete("/usuarios/{usuario_id}", status_code=204)
def eliminar_usuario(
    usuario_id: int,
    db: Session = Depends(get_db)
):
    """Eliminar usuario"""
    repository = UsuarioRepositoryAdapter(db)
    eliminado = repository.delete(usuario_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return None


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.config import get_db, init_db
from Pedidos.domain.pedido import Pedido, PedidoCreate, PedidoUpdate
from Pedidos.infraestructura.adapters.pedido_repository_adapter import PedidoRepositoryAdapter

app = FastAPI(
    title="API de Pedidos - Restaurante",
    description="API REST para gestión de pedidos - Puerto 8002",
    version="1.0.0"
)

# Inicializar la base de datos
init_db()


@app.get("/")
def root():
    """Endpoint raíz"""
    return {
        "message": "API de Pedidos - Restaurante",
        "version": "1.0.0",
        "puerto": 8002
    }


@app.post("/pedidos/", response_model=Pedido, status_code=201)
def crear_pedido(
    pedido: PedidoCreate,
    db: Session = Depends(get_db)
):
    """Crear un nuevo pedido"""
    try:
        repository = PedidoRepositoryAdapter(db)
        return repository.create(pedido)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/pedidos/", response_model=List[Pedido])
def obtener_pedidos(db: Session = Depends(get_db)):
    """Obtener todos los pedidos"""
    repository = PedidoRepositoryAdapter(db)
    return repository.get_all()


@app.get("/pedidos/{pedido_id}", response_model=Pedido)
def obtener_pedido(
    pedido_id: int,
    db: Session = Depends(get_db)
):
    """Obtener un pedido por ID"""
    repository = PedidoRepositoryAdapter(db)
    pedido = repository.get_by_id(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


@app.put("/pedidos/{pedido_id}", response_model=Pedido)
def actualizar_pedido(
    pedido_id: int,
    pedido: PedidoUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un pedido"""
    repository = PedidoRepositoryAdapter(db)
    pedido_actualizado = repository.update(pedido_id, pedido)
    if not pedido_actualizado:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido_actualizado


@app.delete("/pedidos/{pedido_id}", status_code=204)
def eliminar_pedido(
    pedido_id: int,
    db: Session = Depends(get_db)
):
    """Eliminar un pedido"""
    repository = PedidoRepositoryAdapter(db)
    eliminado = repository.delete(pedido_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return None


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
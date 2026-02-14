#!/usr/bin/env python3
"""
Sistema de Gestión de Restaurante - Arquitectura Hexagonal
Archivo principal para iniciar los servidores de Usuarios y Pedidos
"""
import multiprocessing
import uvicorn
import sys


def run_usuarios_api():
    """Iniciar API de usuarios en puerto 8001"""
    try:
        uvicorn.run(
            "Usuarios.infraestructura.api.usuarios_api:app",
            host="127.0.0.1",
            port=8001,
            reload=True
        )
    except Exception as e:
        print(f"❌ Error al iniciar API de Usuarios: {e}")
        sys.exit(1)


def run_pedidos_api():
    """Iniciar API de pedidos en puerto 8002"""
    try:
        uvicorn.run(
            "Pedidos.infraestructura.api.pedidos_api:app",
            host="127.0.0.1",
            port=8002,
            reload=True
        )
    except Exception as e:
        print(f"❌ Error al iniciar API de Pedidos: {e}")
        sys.exit(1)


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🍽️  SISTEMA DE GESTIÓN DE RESTAURANTE".center(60))
    print("Arquitectura Hexagonal".center(60))
    print("="*60 + "\n")
    
    # Crear procesos para cada API
    proceso_usuarios = multiprocessing.Process(target=run_usuarios_api, name="API-Usuarios")
    proceso_pedidos = multiprocessing.Process(target=run_pedidos_api, name="API-Pedidos")
    
    try:
        # Iniciar ambos procesos
        print("🚀 Iniciando servidores...\n")
        
        proceso_usuarios.start()
        print("   ✅ API de Usuarios iniciada en puerto 8001")
        
        proceso_pedidos.start()
        print("   ✅ API de Pedidos iniciada en puerto 8002")
        
        print("\n" + "-"*60)
        print("📡 SERVIDORES ACTIVOS:")
        print("-"*60)
        print("   👤 API Usuarios:")
        print("      • URL: http://localhost:8001")
        print("      • Documentación: http://localhost:8001/docs")
        print()
        print("   📦 API Pedidos:")
        print("      • URL: http://localhost:8002")
        print("      • Documentación: http://localhost:8002/docs")
        print("-"*60)
        print("\n⚠️  Presiona Ctrl+C para detener los servidores\n")
        
        # Esperar a que terminen (o Ctrl+C)
        proceso_usuarios.join()
        proceso_pedidos.join()
        
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("🛑 DETENIENDO SERVIDORES...".center(60))
        print("="*60 + "\n")
        
        # Terminar ambos procesos
        if proceso_usuarios.is_alive():
            proceso_usuarios.terminate()
            print("   ⏹️  API de Usuarios detenida")
            
        if proceso_pedidos.is_alive():
            proceso_pedidos.terminate()
            print("   ⏹️  API de Pedidos detenida")
        
        # Esperar a que terminen completamente
        proceso_usuarios.join()
        proceso_pedidos.join()
        
        print("\n" + "="*60)
        print("✅ SISTEMA DETENIDO CORRECTAMENTE".center(60))
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}\n")
        if proceso_usuarios.is_alive():
            proceso_usuarios.terminate()
        if proceso_pedidos.is_alive():
            proceso_pedidos.terminate()
        sys.exit(1)
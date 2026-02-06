import uvicorn
import threading
from infrastructure.api.usuario_app import create_usuarios_app
from infrastructure.api.pedido_app import create_pedidos_app
from core.config import settings


def run_usuarios_server():
    app = create_usuarios_app()
    uvicorn.run(app, host="0.0.0.0", port=settings.usuarios_port, log_level="info")


def run_pedidos_server():
    app = create_pedidos_app()
    uvicorn.run(app, host="0.0.0.0", port=settings.pedidos_port, log_level="info")


def main():
    print("=" * 55)
    print(f"  {settings.app_name} v{settings.version}")
    print("=" * 55)
    print(f"  USUARIOS:  http://localhost:{settings.usuarios_port}/docs")
    print(f"  PEDIDOS:   http://localhost:{settings.pedidos_port}/docs")
    print("=" * 55)
    
    usuarios_thread = threading.Thread(target=run_usuarios_server, daemon=True)
    pedidos_thread = threading.Thread(target=run_pedidos_server, daemon=True)
    
    usuarios_thread.start()
    pedidos_thread.start()
    
    try:
        usuarios_thread.join()
        pedidos_thread.join()
    except KeyboardInterrupt:
        print("\nServidores detenidos")


if __name__ == "__main__":
    main()




"""Conexión TCP del servidor. Basado en el ejemplo de clase."""
import socket


def cerrar_conexion(red):
    if red["conexion"] is not None:
        try:
            red["conexion"].close()
        except OSError:
            pass
    if red["servidor"] is not None:
        try:
            red["servidor"].close()
        except OSError:
            pass
    red["conexion"] = None
    red["servidor"] = None
    red["buffer"] = ""


def crear_servidor_tcp(red, puerto):
    cerrar_conexion(red)
    s = socket.socket()
    try:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("0.0.0.0", puerto))
        s.listen(1)
        # Pygame debe seguir dibujando mientras espera.
        s.setblocking(False)
        red["servidor"] = s
    except OSError:
        s.close()
        raise


def aceptar_cliente(red):
    try:
        conn, addr = red["servidor"].accept()
        conn.setblocking(False)
        red["conexion"] = conn
        return True
    except BlockingIOError:
        return False
    except OSError:
        return False

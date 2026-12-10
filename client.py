"""Conexión TCP del cliente y envío/recepción de jugadas."""
import socket
from server import cerrar_conexion


def conectar_cliente(red, ip, puerto):
    cerrar_conexion(red)
    s = socket.socket()
    try:
        s.settimeout(3)
        s.connect((ip, puerto))
        # No bloquear la interfaz de Pygame.
        s.setblocking(False)
        red["conexion"] = s
        return True
    except OSError:
        s.close()
        return False


def enviar_mensaje(red, mensaje):
    if red["conexion"] is None:
        return
    try:
        # El salto de línea separa las jugadas recibidas.
        red["conexion"].sendall((mensaje + "\n").encode())
    except (ConnectionError, OSError):
        cerrar_conexion(red)
        red["desconectado"] = True


def recibir_mensajes(red):
    if red["conexion"] is None:
        if red.get("desconectado", False):
            red["desconectado"] = False
            return None
        return []

    try:
        datos = red["conexion"].recv(1024)
        if datos == b"":
            cerrar_conexion(red)
            return None
        red["buffer"] = red["buffer"] + datos.decode()
    except BlockingIOError:
        pass
    except (ConnectionError, OSError, UnicodeError):
        cerrar_conexion(red)
        return None

    mensajes = []
    while "\n" in red["buffer"]:
        partes = red["buffer"].split("\n", 1)
        mensajes.append(partes[0])
        red["buffer"] = partes[1]
    return mensajes

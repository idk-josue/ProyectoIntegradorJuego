"""Juego Tres en Raya (modo local y modo en red)"""


import pygame
import socket

from game_logic import (
crear_tablero ,
validar_jugada ,
registro_jugada ,
comprobar_ganador ,
comprobacion_empate 
)


# configuracion pygame

pygame .init ()

ANCHO =600 
ALTO =720 

pantalla =pygame .display .set_mode ((ANCHO ,ALTO ))
pygame .display .set_caption ("Tres en Raya - Navidad")

reloj =pygame .time .Clock ()

PUERTO =5000 
IP_SERVIDOR ="192.168.50.10"

# COLORES DE NAVIDAD 
FONDO_ARRIBA = (14, 55, 43)
FONDO_ABAJO = (7, 29, 30)
PANEL = (20, 74, 59)
CELDA = (31, 91, 73)
CELDA_HOVER = (49, 118, 95)
BLANCO = (250, 249, 240)
TEXTO_SUAVE = (212, 226, 215)
TEXTO_OSCURO = (28, 42, 35)
COLOR_X = (242, 197, 91)  # dorado
COLOR_O = (232, 83, 83)   # rojo
BOTON_AMARILLO = (239, 192, 87)
BOTON_NARANJA = (174, 48, 56)
BOTON_GRIS = (54, 103, 87)
VERDE = (133, 224, 166)
ROJO = (255, 153, 153)
NIEVE = (240, 250, 247)

# FUENTES

NOMBRES_FUENTE ="arial,dejavusans,liberationsans,freesans"

fuente_titulo =pygame .font .SysFont (NOMBRES_FUENTE ,48 ,bold =True )
fuente_texto =pygame .font .SysFont (NOMBRES_FUENTE ,25 ,bold =True )
fuente_pequena =pygame .font .SysFont (NOMBRES_FUENTE ,18 )


# FONDO CON DEGRADADO 

fondo_img =pygame .Surface ((ANCHO ,ALTO ))

for linea_y in range (ALTO ):
    t =linea_y /ALTO 
    rojo =int (FONDO_ARRIBA [0 ]+(FONDO_ABAJO [0 ]-FONDO_ARRIBA [0 ])*t )
    verde =int (FONDO_ARRIBA [1 ]+(FONDO_ABAJO [1 ]-FONDO_ARRIBA [1 ])*t )
    azul =int (FONDO_ARRIBA [2 ]+(FONDO_ABAJO [2 ]-FONDO_ARRIBA [2 ])*t )
    color_linea =(rojo ,verde ,azul )
    pygame .draw .line (fondo_img ,color_linea ,(0 ,linea_y ),(ANCHO ,linea_y ))


    # ESTADOS DEL JUEGO

MENU ="menu"
INGRESAR_IP ="ingresar_ip"
ESPERANDO ="esperando"
PARTIDA ="partida"
RESULTADO ="resultado"

partida = {}
partida["estado"] =MENU 

partida["tablero"] =crear_tablero ()
partida["jugador"] ="X"
partida["resultado"] =""
partida["resultado_color"] =VERDE 
partida["ganador_final"] =""# "X", "O" o "" (empate)

partida["modo"] ="local"# "local", "anfitrion" o "cliente"
partida["mi_simbolo"] ="X"# solo se usa en modo red
partida["ip_texto"] =""
partida["mi_ip"] ="" 
partida["mensaje_error"] =""
partida["victorias_x"] = 0
partida["victorias_o"] = 0
partida["empates"] = 0
partida["aviso"] = ""
partida["ip_local"] = ""

# POSICIONES DEL TABLERO

TAMANO_CASILLA =150 
INICIO_X =75 
INICIO_Y =190 


# BOTONES 

BTN_LOCAL =pygame .Rect (150 ,300 ,300 ,55 )
BTN_CREAR =pygame .Rect (150 ,370 ,300 ,55 )
BTN_UNIRSE =pygame .Rect (150 ,440 ,300 ,55 )
BTN_SALIR =pygame .Rect (150 ,510 ,300 ,55 )

CAJA_IP =pygame .Rect (150 ,300 ,300 ,55 )
BTN_CONECTAR =pygame .Rect (150 ,400 ,300 ,55 )
BTN_VOLVER_IP =pygame .Rect (150 ,475 ,300 ,55 )

BTN_CANCELAR =pygame .Rect (150 ,500 ,300 ,55 )

BTN_MENU =pygame .Rect (80 ,675 ,180 ,35 )
BTN_REINICIAR =pygame .Rect (340 ,675 ,180 ,35 )

BTN_VOLVER =pygame .Rect (150 ,440 ,300 ,60 )
BTN_MENU_FINAL =pygame .Rect (150 ,520 ,300 ,60 )


# RED (sockets)

# Los datos de conexión se guardan juntos en un diccionario.
# Así no necesitamos "global servidor" ni "global buffer_red".
red ={"servidor":None ,"conexion":None ,"buffer":""}


def cerrar_red ():
    from server import cerrar_conexion 
    cerrar_conexion (red )


def crear_servidor ():
    from server import crear_servidor_tcp 
    crear_servidor_tcp (red ,PUERTO )


def esperar_cliente ():
    from server import aceptar_cliente 
    return aceptar_cliente (red )


def conectar_al_servidor (ip ):
    from client import conectar_cliente 
    return conectar_cliente (red ,ip ,PUERTO )


def enviar (mensaje ):
    from client import enviar_mensaje 
    enviar_mensaje (red ,mensaje )


def recibir ():
    from client import recibir_mensajes 
    return recibir_mensajes (red )

    # FUNCIONES GRÁFICAS

def aclarar (color ,cantidad =25 ):
    rojo =min (255 ,color [0 ]+cantidad )
    verde =min (255 ,color [1 ]+cantidad )
    azul =min (255 ,color [2 ]+cantidad )
    return (rojo ,verde ,azul )


def oscurecer (color ,cantidad =40 ):
    rojo =max (0 ,color [0 ]-cantidad )
    verde =max (0 ,color [1 ]-cantidad )
    azul =max (0 ,color [2 ]-cantidad )
    return (rojo ,verde ,azul )


def dibujar_fondo():
    pantalla.blit(fondo_img, (0, 0))
    for i in range(32):
        x = (i * 97 + 29) % ANCHO
        y = (i * 139 + 51) % ALTO
        radio = 1 + i % 3
        pygame.draw.circle(pantalla, NIEVE, (x, y), radio)
    pygame.draw.line(pantalla, COLOR_X, (36, 34), (564, 34), 2)
    pygame.draw.line(pantalla, COLOR_X, (36, 695), (564, 695), 2)
    # Copos en forma de estrella, sin imagenes externas.
    for x, y in [(54, 85), (535, 115), (90, 580), (515, 610)]:
        pygame.draw.line(pantalla, NIEVE, (x-6, y), (x+6, y), 2)
        pygame.draw.line(pantalla, NIEVE, (x, y-6), (x, y+6), 2)
        pygame.draw.line(pantalla, NIEVE, (x-4, y-4), (x+4, y+4), 1)
        pygame.draw.line(pantalla, NIEVE, (x-4, y+4), (x+4, y-4), 1)


def dibujar_marcador(y):
    texto = "X: " + str(partida["victorias_x"]) + "    O: " + str(partida["victorias_o"]) + "    Empates: " + str(partida["empates"])
    dibujar_texto(texto, fuente_pequena, BLANCO, ANCHO // 2, y)


def obtener_ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect((IP_SERVIDOR, PUERTO))
        ip = s.getsockname()[0]
    except OSError:
        ip = "No disponible (revisa ipconfig)"
    s.close()
    return ip


def mostrar_aviso():
    if partida["aviso"] != "":
        dibujar_texto(partida["aviso"], fuente_pequena, ROJO, ANCHO // 2, 637)


def dibujar_texto (texto ,fuente ,color ,x ,y ):
    imagen =fuente .render (texto ,True ,color )
    rectangulo =imagen .get_rect (center =(x ,y ))
    pantalla .blit (imagen ,rectangulo )


def dentro_de_boton (rectangulo ,posicion ):
    x =posicion [0 ]
    y =posicion [1 ]
    if x >=rectangulo .left and x <=rectangulo .right :
        if y >=rectangulo .top and y <=rectangulo .bottom :
            return True 
    return False 


def dibujar_boton (texto ,rect ,color =BOTON_AMARILLO ):
# Si el mouse está encima, el botón se aclara un poco
    if dentro_de_boton (rect ,pygame .mouse .get_pos ()):
        color =aclarar (color )

    luminosidad =0.299 *color [0 ]+0.587 *color [1 ]+0.114 *color [2 ]
    if luminosidad >150 :
        color_texto =TEXTO_OSCURO 
    else :
        color_texto =BLANCO 

    pygame .draw .rect (
    pantalla ,
    oscurecer (color ,70 ),
    rect .move (0 ,4 ),
    border_radius =15 
    )

    pygame .draw .rect (pantalla ,color ,rect ,border_radius =15 )

    fuente_boton = fuente_texto
    if fuente_boton.size(texto)[0] > rect.width - 20:
        fuente_boton = fuente_pequena
    dibujar_texto(texto, fuente_boton, color_texto, rect.centerx, rect.centery)


def dibujar_x (cx ,cy ,tam ,grosor ,color =COLOR_X ):
    pygame .draw .line (
    pantalla ,color ,
    (cx -tam ,cy -tam ),(cx +tam ,cy +tam ),grosor 
    )
    pygame .draw .line (
    pantalla ,color ,
    (cx +tam ,cy -tam ),(cx -tam ,cy +tam ),grosor 
    )


def dibujar_o (cx ,cy ,radio ,grosor ,color =COLOR_O ):
    pygame .draw .circle (pantalla ,color ,(cx ,cy ),radio ,grosor )


def dibujar_nieve_simbolo(cx, cy, tam):
    # Tres copos blancos decoran X y O 
    pygame.draw.circle(pantalla, NIEVE, (cx - tam // 2, cy - tam // 2), 4)
    pygame.draw.circle(pantalla, NIEVE, (cx + tam // 2, cy - tam // 3), 3)
    pygame.draw.circle(pantalla, NIEVE, (cx, cy + tam // 2), 3)
    pygame.draw.line(pantalla, NIEVE, (cx-8, cy-tam//2), (cx+8, cy-tam//2), 2)
    pygame.draw.line(pantalla, NIEVE, (cx, cy-tam//2-7), (cx, cy-tam//2+7), 2)


def dibujar_tarjeta (rect ):
    """Panel redondeado con sombra suave."""
    pygame .draw .rect (
    pantalla ,oscurecer (PANEL ,18 ),rect .move (0 ,6 ),border_radius =20 
    )
    pygame .draw .rect (pantalla ,PANEL ,rect ,border_radius =20 )


def dibujar_error ():
    if partida["mensaje_error"] !="":
        dibujar_texto (partida["mensaje_error"] ,fuente_pequena ,ROJO ,ANCHO //2 ,650 )


        # MENÚ PRINCIPAL

def mostrar_menu ():

    dibujar_fondo ()

    dibujar_texto ("TRES EN RAYA",fuente_titulo ,BLANCO ,ANCHO //2 ,130 )

    dibujar_x (ANCHO //2 -45 ,205 ,20 ,7 )
    dibujar_o (ANCHO //2 +45 ,205 ,24 ,7 )

    dibujar_texto (
    "Edición navideña  -  Juega y celebra",
    fuente_pequena ,
    TEXTO_SUAVE ,
    ANCHO //2 ,
    262 
    )

    dibujar_boton ("JUGAR LOCAL",BTN_LOCAL ,BOTON_AMARILLO )
    dibujar_boton ("CREAR PARTIDA EN RED",BTN_CREAR ,BOTON_AMARILLO )
    dibujar_boton ("UNIRSE A PARTIDA",BTN_UNIRSE ,BOTON_NARANJA )
    dibujar_boton ("SALIR",BTN_SALIR ,BOTON_GRIS )

    dibujar_marcador(595)
    # Muñeco de nieve 
    pygame.draw.circle(pantalla, NIEVE, (543, 546), 18)
    pygame.draw.circle(pantalla, NIEVE, (543, 521), 13)
    pygame.draw.circle(pantalla, TEXTO_OSCURO, (539, 518), 2)
    pygame.draw.circle(pantalla, TEXTO_OSCURO, (547, 518), 2)
    pygame.draw.line(pantalla, COLOR_O, (530, 536), (556, 536), 4)
    dibujar_error ()


    # PANTALLA PARA ESCRIBIR LA IP

def mostrar_ingresar_ip ():

    dibujar_fondo ()

    dibujar_texto ("UNIRSE A PARTIDA",fuente_titulo ,BLANCO ,ANCHO //2 ,150 )
    dibujar_texto (
    "Escribe la IP del jugador que creó la partida",
    fuente_pequena ,
    TEXTO_SUAVE ,
    ANCHO //2 ,
    250 
    )

    pygame .draw .rect (pantalla ,CELDA ,CAJA_IP ,border_radius =12 )
    pygame .draw .rect (pantalla ,COLOR_X ,CAJA_IP ,3 ,border_radius =12 )

    if (pygame .time .get_ticks ()//500 )%2 ==0 :
        cursor ="|"
    else :
        cursor =""

    dibujar_texto (
    partida["ip_texto"] +cursor ,
    fuente_texto ,
    BLANCO ,
    CAJA_IP .centerx ,
    CAJA_IP .centery 
    )

    dibujar_boton ("CONECTAR",BTN_CONECTAR ,BOTON_AMARILLO )
    dibujar_boton ("VOLVER",BTN_VOLVER_IP ,BOTON_GRIS )

    dibujar_error ()


    # PANTALLA DE ESPERA (anfitrión)

def mostrar_esperando ():

    dibujar_fondo ()

    dibujar_texto ("PARTIDA CREADA",fuente_titulo ,BLANCO ,ANCHO //2 ,130 )

    dibujar_texto (
    "Esperando al otro jugador",
    fuente_texto ,
    COLOR_O ,
    ANCHO //2 ,
    230 
    )

    puntos ="."*((pygame .time .get_ticks ()//500 )%4 )
    dibujar_texto (puntos ,fuente_texto ,COLOR_O ,ANCHO //2 ,262 )

    tarjeta =pygame .Rect (75 ,305 ,450 ,130 )
    dibujar_tarjeta (tarjeta )

    dibujar_texto ("Tu IP es:",fuente_pequena ,TEXTO_SUAVE ,ANCHO //2 ,340 )
    dibujar_texto (partida["mi_ip"] ,fuente_texto ,COLOR_X ,ANCHO //2 ,390 )

    dibujar_texto (
    "Dile al otro jugador que escriba esta IP",
    fuente_pequena ,
    TEXTO_SUAVE ,
    ANCHO //2 ,
    465 
    )

    dibujar_boton ("CANCELAR",BTN_CANCELAR ,BOTON_GRIS )


    # TABLERO

def casilla_bajo_mouse ():
    """Devuelve el índice (0-8) de la casilla bajo el mouse, o None."""
    x ,y =pygame .mouse .get_pos ()

    if x >=INICIO_X and x <INICIO_X +3 *TAMANO_CASILLA and y >=INICIO_Y and y <INICIO_Y +3 *TAMANO_CASILLA :
        columna =(x -INICIO_X )//TAMANO_CASILLA 
        fila =(y -INICIO_Y )//TAMANO_CASILLA 
        return fila *3 +columna 

    return None 


def es_mi_turno ():
    return partida["modo"] =="local"or partida["jugador"] ==partida["mi_simbolo"] 


def mostrar_tablero ():

    dibujar_tarjeta (pygame .Rect (55 ,165 ,490 ,490 ))

    hover =casilla_bajo_mouse ()

    for i in range (9 ):

        fila =i //3 
        columna =i %3 

        rect =pygame .Rect (
        INICIO_X +columna *TAMANO_CASILLA +6 ,
        INICIO_Y +fila *TAMANO_CASILLA +6 ,
        TAMANO_CASILLA -12 ,
        TAMANO_CASILLA -12 
        )

        # La casilla se ilumina solo si está libre y es tu turno
        if i ==hover and partida["tablero"] [i ]==0 and es_mi_turno ():
            color_celda =CELDA_HOVER 
        else :
            color_celda =CELDA 

        pygame .draw .rect (pantalla ,color_celda ,rect ,border_radius =16 )

        if partida["tablero"] [i ]=="X":
            dibujar_x (rect .centerx ,rect .centery ,35 ,10 )
            dibujar_nieve_simbolo(rect.centerx, rect.centery, 65)

        elif partida["tablero"] [i ]=="O":
            dibujar_o (rect .centerx ,rect .centery ,40 ,10 )
            dibujar_nieve_simbolo(rect.centerx, rect.centery, 65)


            # PARTIDA

def mostrar_partida ():

    dibujar_fondo ()

    dibujar_texto ("TRES EN RAYA",fuente_titulo ,BLANCO ,ANCHO //2 ,65 )

    if partida["jugador"] =="X":
        color_turno =COLOR_X 
    else :
        color_turno =COLOR_O 

    if partida["modo"] =="local":
        texto_turno ="Turno del jugador "+partida["jugador"] 
        info ="Modo local"
    else :
        info ="En red - Eres " + partida["mi_simbolo"] + " - IP: " + obtener_ip_local() 
        if partida["jugador"] ==partida["mi_simbolo"] :
            texto_turno ="Tu turno"
        else :
            texto_turno ="Turno del rival"

    etiqueta =pygame .Rect (0 ,0 ,300 ,40 )
    etiqueta .center =(ANCHO //2 ,118 )

    pygame .draw .rect (pantalla ,color_turno ,etiqueta ,border_radius =20 )
    dibujar_texto (
    texto_turno ,
    fuente_texto ,
    TEXTO_OSCURO ,
    etiqueta .centerx ,
    etiqueta .centery 
    )

    dibujar_texto (info ,fuente_pequena ,TEXTO_SUAVE ,ANCHO //2 ,150 )
    dibujar_marcador(172)

    mostrar_tablero ()
    mostrar_aviso()

    dibujar_boton ("MENU",BTN_MENU ,BOTON_GRIS )
    dibujar_boton ("REINICIAR",BTN_REINICIAR ,BOTON_GRIS )


    # PANTALLA DE RESULTADO

def mostrar_resultado ():

    dibujar_fondo ()

    dibujar_texto ("FIN DE LA PARTIDA",fuente_titulo ,BLANCO ,ANCHO //2 ,140 )

    # Dibujo grande del ganador (o ambos si hay empate)
    if partida["ganador_final"] =="X":
        dibujar_x (ANCHO //2 ,260 ,45 ,14 )
    elif partida["ganador_final"] =="O":
        dibujar_o (ANCHO //2 ,260 ,52 ,14 )
    else :
        dibujar_x (ANCHO //2 -60 ,260 ,32 ,11 )
        dibujar_o (ANCHO //2 +60 ,260 ,38 ,11 )

    dibujar_texto (partida["resultado"] ,fuente_texto ,partida["resultado_color"] ,ANCHO //2 ,360 )
    dibujar_marcador(400)

    dibujar_boton ("VOLVER A JUGAR",BTN_VOLVER ,BOTON_AMARILLO )
    dibujar_boton ("MENU PRINCIPAL",BTN_MENU_FINAL ,BOTON_GRIS )

    # LÓGICA DE LA PARTIDA

def iniciar_partida ():


    partida["tablero"] =crear_tablero ()
    partida["jugador"] ="X"
    partida["resultado"] =""
    partida["ganador_final"] =""
    partida["mensaje_error"] =""
    partida["aviso"] =""
    partida["estado"] =PARTIDA 


def volver_al_menu ():


    cerrar_red ()
    partida["modo"] ="local"
    partida["estado"] =MENU 


def aplicar_jugada (jugada ,simbolo ):
    """Registra la jugada y revisa si hay ganador, empate o cambia el turno."""


    registro_jugada (partida["tablero"] ,jugada ,simbolo )

    ganador =comprobar_ganador (partida["tablero"] )

    if ganador !=0 :

        partida["ganador_final"] =ganador 

        if partida["modo"] =="local":
            partida["resultado"] ="¡Ganó el jugador "+ganador +"!"
            partida["resultado_color"] =VERDE 
        elif ganador ==partida["mi_simbolo"] :
            partida["resultado"] ="¡Ganaste!"
            partida["resultado_color"] =VERDE 
        else :
            partida["resultado"] ="Perdiste, ganó el rival"
            partida["resultado_color"] =ROJO 

        partida["estado"] =RESULTADO
        if ganador == "X":
            partida["victorias_x"] += 1
        else:
            partida["victorias_o"] += 1

    elif comprobacion_empate (partida["tablero"] ):

        partida["ganador_final"] =""
        partida["resultado"] ="¡La partida terminó en empate!"
        partida["resultado_color"] =BLANCO 
        partida["estado"] =RESULTADO
        partida["empates"] += 1

    else :

        if partida["jugador"] =="X":
            partida["jugador"] ="O"
        else :
            partida["jugador"] ="X"


def reiniciar_partida ():
    """Reinicia la partida y, si es en red, avisa al otro jugador."""

    if partida["modo"] !="local":
        enviar ("R")

    iniciar_partida ()


def procesar_red ():
    """Lee los mensajes del otro jugador (se llama en cada vuelta del bucle)."""


    mensajes =recibir ()

    if mensajes ==None :
        volver_al_menu ()
        partida["mensaje_error"] ="El otro jugador se desconectó"
        return 

    for mensaje in mensajes :

        if len (mensaje )>0 and mensaje [0 ]=="J":

            jugada =mensaje [1 :]
            if partida["mi_simbolo"] =="X":
                rival ="O"
            else :
                rival ="X"

            if partida["jugador"] ==rival and validar_jugada (partida["tablero"] ,jugada ):
                aplicar_jugada (jugada ,rival )

        elif mensaje =="R":
            iniciar_partida ()
    
            # MANEJO DE CLICS Y TECLADO

def clic_menu (posicion ):


    partida["mensaje_error"] =""

    if dentro_de_boton (BTN_LOCAL ,posicion ):
        cerrar_red ()
        partida["modo"] ="local"
        iniciar_partida ()

    elif dentro_de_boton (BTN_CREAR ,posicion ):
        try :
            crear_servidor ()
            partida["modo"] ="anfitrion"
            partida["mi_simbolo"] ="X"
            partida["mi_ip"] =obtener_ip_local() 
            partida["estado"] =ESPERANDO 
        except OSError :
            cerrar_red ()
            partida["mensaje_error"] ="No se pudo abrir el puerto 5000"

    elif dentro_de_boton (BTN_UNIRSE ,posicion ):
        partida["estado"] =INGRESAR_IP 

    elif dentro_de_boton (BTN_SALIR ,posicion ):
        partida["ejecutando"] =False 


def intentar_conexion ():


    if partida["ip_texto"].strip() == "":
        partida["mensaje_error"] ="Escribe la IP primero"
        return 

    partida["mensaje_error"] ="Conectando..."
    mostrar_ingresar_ip ()
    pygame .display .flip ()

    try:
        partes_ip = partida["ip_texto"].split(".")
        if len(partes_ip) != 4:
            raise ValueError
        for parte in partes_ip:
            numero = int(parte)
            if numero < 0 or numero > 255:
                raise ValueError
    except ValueError:
        partida["mensaje_error"] = "IP inválida. Escribe 4 números con puntos"
        return

    if conectar_al_servidor (partida["ip_texto"] ):
        partida["modo"] ="cliente"
        partida["mi_simbolo"] ="O"
        partida["ip_local"] = obtener_ip_local()
        iniciar_partida ()
    else :
        partida["mensaje_error"] ="No se pudo conectar. Revisa la IP"


def clic_ingresar_ip (posicion ):


    if dentro_de_boton (BTN_CONECTAR ,posicion ):
        intentar_conexion ()

    elif dentro_de_boton (BTN_VOLVER_IP ,posicion ):
        partida["mensaje_error"] =""
        partida["estado"] =MENU 


def teclado_ingresar_ip (evento ):


    if evento .key ==pygame .K_BACKSPACE :
        partida["ip_texto"] =partida["ip_texto"] [:-1 ]

    elif evento .key in (pygame .K_RETURN ,pygame .K_KP_ENTER ):
        intentar_conexion ()

    elif evento .unicode in "0123456789.":
        if len (partida["ip_texto"] )<15 :
            partida["ip_texto"] +=evento .unicode 


def clic_esperando (posicion ):

    if dentro_de_boton (BTN_CANCELAR ,posicion ):
        volver_al_menu ()


def clic_partida (posicion ):

    if dentro_de_boton (BTN_MENU ,posicion ):
        volver_al_menu ()

    elif dentro_de_boton (BTN_REINICIAR ,posicion ):
        reiniciar_partida ()

    elif es_mi_turno ():

        casilla =casilla_bajo_mouse ()

        if casilla is not None :

            jugada =str (casilla +1 )

            if validar_jugada (partida["tablero"] ,jugada ):
                partida["aviso"] = ""
                simbolo =partida["jugador"] 
                aplicar_jugada (jugada ,simbolo )

                if partida["modo"] !="local":
                    enviar ("J"+jugada )
            else:
                partida["aviso"] = "Casilla ocupada. Elige otra."
    else:
        partida["aviso"] = "Espera tu turno para jugar."


def clic_resultado (posicion ):

    if dentro_de_boton (BTN_VOLVER ,posicion ):
        reiniciar_partida ()

    elif dentro_de_boton (BTN_MENU_FINAL ,posicion ):
        volver_al_menu ()

        # BUCLE PRINCIPAL

partida["ejecutando"] =True 

while partida["ejecutando"] :

    for evento in pygame .event .get ():

        if evento .type ==pygame .QUIT :
            partida["ejecutando"] =False 

        elif evento .type ==pygame .KEYDOWN and partida["estado"] ==INGRESAR_IP :
            teclado_ingresar_ip (evento )

        elif evento .type ==pygame .MOUSEBUTTONDOWN and evento .button ==1 :

            if partida["estado"] ==MENU :
                clic_menu (evento .pos )

            elif partida["estado"] ==INGRESAR_IP :
                clic_ingresar_ip (evento .pos )

            elif partida["estado"] ==ESPERANDO :
                clic_esperando (evento .pos )

            elif partida["estado"] ==PARTIDA :
                clic_partida (evento .pos )

            elif partida["estado"] ==RESULTADO :
                clic_resultado (evento .pos )

                # Red: el anfitrión espera al cliente y ambos reciben jugadas
    if partida["estado"] ==ESPERANDO :
        if esperar_cliente ():
            iniciar_partida ()

    elif partida["modo"] !="local":
        if partida["estado"] ==PARTIDA or partida["estado"] ==RESULTADO :
            procesar_red ()

            # Dibujar la pantalla correspondiente
    if partida["estado"] ==MENU :
        mostrar_menu ()

    elif partida["estado"] ==INGRESAR_IP :
        mostrar_ingresar_ip ()

    elif partida["estado"] ==ESPERANDO :
        mostrar_esperando ()

    elif partida["estado"] ==PARTIDA :
        mostrar_partida ()

    elif partida["estado"] ==RESULTADO :
        mostrar_resultado ()

    pygame .display .flip ()

    reloj .tick (60 )


cerrar_red ()
pygame .quit ()

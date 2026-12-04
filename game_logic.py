"""Reglas compartidas del juego Tres en raya."""

# DF1: DESARROLLO DE LA PARTIDA
def crear_tablero():
    return [0, 0, 0, 0, 0, 0, 0, 0, 0]


# DF2: VALIDACIÓN DE LA JUGADA
# RF04: Validar la jugada
# RF06: Evitar casillas ocupadas
def validar_jugada(tablero, jugada):
    if not isinstance(jugada, str) or not jugada.isdigit():
        return False
    elif int(jugada) < 1 or int(jugada) > 9:
        return False
    elif tablero[int(jugada) - 1] != 0:
        return False
    else:
        return True


# DF1: DESARROLLO DE LA PARTIDA
def registro_jugada(tablero, jugada, jugador):
    posicion = int(jugada) - 1
    tablero[posicion] = jugador
    return tablero


# DF3: FIN DE LA PARTIDA
# RF07: Identificar al ganador
def comprobar_ganador(tablero):
    combinaciones = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in combinaciones:
        if tablero[a] != 0 and tablero[a] == tablero[b] == tablero[c]:
            return tablero[a]
    return 0


# DF3: FIN DE LA PARTIDA
# RF08: Detectar empate
def comprobacion_empate(tablero):
    return 0 not in tablero and comprobar_ganador(tablero) == 0

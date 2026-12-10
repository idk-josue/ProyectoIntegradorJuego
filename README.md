# Proyecto Integrador: Tres en Raya

**Universidad:** Universidad Internacional del Ecuador (UIDE)
**Asignaturas:** Lógica de Programación, Introducción a Redes, Arquitectura de Computadoras, Ingeniería y Pensamiento Humano y Effective Communication
**Nivel:** Primer nivel
**Fase:** 4 de 6 – Desarrollo e integración en máquinas virtuales
**Lenguaje:** Python (con Pygame para la interfaz gráfica)

---

## 1. Descripción del proyecto

Videojuego de Tres en Raya desarrollado en Python. El objetivo del proyecto integrador es aplicar los conocimientos de las diferentes asignaturas.

El desarrollo se realiza por fases: los algoritmos se diseñaron primero con RAPTOR (Fase 2) y luego se implementaron en Python.

En esta cuarta fase el juego cuenta con:

- **Modo local:** dos jugadores juegan en el mismo computador, con menú, validación de jugadas y detección de ganador o empate.
- **Modo en red:** dos jugadores juegan en computadores distintos mediante sockets TCP. Un jugador crea la partida y el otro se une con la IP. Este modo se probó en una arquitectura cliente-servidor entre **dos máquinas virtuales de VirtualBox** (ver sección 6).

## 2. Integrantes

- Sophie Salomé Romero Zaragocín
- Josué Emmanuel Carrión Galvéz

## 3. Estructura del repositorio

```
ProyectoIntegradorJuego/
│
├── juego.py                  # Interfaz (Pygame), menú y desarrollo de la partida
├── game_logic.py             # Reglas del juego (sin input ni print)
├── server.py                 # Conexión TCP del Jugador 1 (anfitrión)
├── client.py                 # Conexión TCP del Jugador 2 y envío/recepción de mensajes
├── COMANDOS_VERIFICACION.md  # Comandos usados para verificar el modo en red en las VMs
├── requirements.txt          # Dependencias (pygame)
├── .gitignore                # Archivos que no se suben (__pycache__, etc.)
│
├── diseno/
│   └── Diagramas de flujo de la Fase 2 (RAPTOR)
│
├── LICENSE
└── README.md
```

## 4. Descripción de los archivos

| Archivo | Función |
|---|---|
| `juego.py` | Menú principal, pantallas, manejo de clics y teclado, y bucle principal del juego. Importa las funciones de `game_logic.py`. |
| `game_logic.py` | Lógica del juego en funciones: crear el tablero, validar la jugada, registrarla, identificar al ganador y detectar el empate. No usa `input` ni `print`. |
| `server.py` | Crea el socket del servidor, espera la conexión del cliente y cierra las conexiones. |
| `client.py` | Conecta al cliente con el servidor, envía las jugadas y recibe los mensajes del otro jugador. |
| `COMANDOS_VERIFICACION.md` | Comandos de Windows (`ping`, `tasklist`, `netstat`) para comprobar la comunicación, el proceso del juego y la conexión de red. |
| `diseno/` | Diagramas de flujo realizados en RAPTOR durante la Fase 2. |

## 5. Cómo ejecutar el proyecto

### Requisitos

- Python 3 instalado.
- Pygame: `pip install pygame` (o `pip install -r requirements.txt`)
- Visual Studio Code (opcional, es el editor que usamos).
- Todos los archivos del repositorio en la misma carpeta.

### Modo local

```
python juego.py
```

En el menú, seleccionar **JUGAR LOCAL**. Se juega con el mouse haciendo clic en las casillas; el jugador X empieza y los turnos se alternan.

### Modo en red

1. En el computador (o máquina virtual) del **Jugador 1**, ejecutar `python juego.py` y seleccionar **CREAR PARTIDA EN RED**. La pantalla muestra "Partida creada", la IP del equipo y queda esperando al otro jugador.
2. En el computador del **Jugador 2**, ejecutar `python juego.py`, seleccionar **UNIRSE A PARTIDA**, escribir la IP del Jugador 1 y presionar **CONECTAR**.
3. Los dos equipos deben estar en la misma red. El puerto usado es el **5000**.
4. En `juego.py` la constante `IP_SERVIDOR` (192.168.50.10) se usa para que el programa detecte la IP local del anfitrión y la muestre en pantalla; si cambia la red, hay que actualizarla.
5. El Jugador 1 (anfitrión) juega con **X** y el Jugador 2 (cliente) con **O**. Los mensajes entre ambos son de texto: `J<n>` envía la jugada en la casilla n (1 a 9) y `R` indica reiniciar la partida.

## 6. Integración en máquinas virtuales (Fase 4: pruebas de funcionamiento)

El juego se probó en modalidad multijugador usando dos máquinas virtuales de VirtualBox con Windows, conectadas en la misma red.

| Máquina virtual | IP | Rol en la partida |
|---|---|---|
| UIDE-CLIENTE | 192.168.50.11 | Crea la partida (anfitrión, abre el socket TCP en el puerto 5000 y juega con X) |
| UIDE-SERVIDOR | 192.168.50.10 | Se une escribiendo la IP del anfitrión (cliente TCP, juega con O) |

**Procedimiento de prueba**

1. Clonar el repositorio en ambas máquinas virtuales e instalar Pygame (`pip install pygame`).
2. Verificar la comunicación entre las VMs con `ping`.
3. En la VM anfitriona, ejecutar `python juego.py` y seleccionar **CREAR PARTIDA EN RED**. Queda en "Esperando al otro jugador" mostrando su IP.
4. En la otra VM, ejecutar `python juego.py`, elegir **UNIRSE A PARTIDA**, escribir `192.168.50.11` y presionar **CONECTAR**.
5. Jugar una partida completa verificando que cada jugada aparece en ambas pantallas y que los turnos se alternan.
6. Con la partida en curso, identificar el proceso y la conexión de red con `tasklist` y `netstat`.

Los comandos y la forma de interpretar sus resultados están en [`COMANDOS_VERIFICACION.md`](COMANDOS_VERIFICACION.md).

**Video demostrativo:** (pegar aquí el enlace del video)

## 7. Tabla de funciones

El tablero se guarda en una lista de 9 posiciones (0 = vacía, "X" o "O" = ocupada). El estado general de la partida se guarda en el diccionario `partida`.

| Función | Archivo | Recibe | Devuelve | Diagrama de la Fase 2 |
|---|---|---|---|---|
| `crear_tablero()` | game_logic.py (líneas 4-5) | Nada | Lista de 9 ceros | DF1 – Desarrollo de la partida |
| `validar_jugada(tablero, jugada)` | game_logic.py (líneas 11-19) | Tablero (lista) y jugada (texto) | `True` si es un número del 1 al 9 y la casilla está libre; `False` en caso contrario | DF2 – Validación de la jugada |
| `registro_jugada(tablero, jugada, jugador)` | game_logic.py (líneas 23-26) | Tablero, jugada (texto del 1 al 9) y jugador ("X" u "O") | El tablero con la jugada registrada | DF1 – Desarrollo de la partida |
| `comprobar_ganador(tablero)` | game_logic.py (líneas 31-40) | Tablero | "X" u "O" si hay una línea ganadora; 0 si no hay ganador | DF3 – Fin de la partida |
| `comprobacion_empate(tablero)` | game_logic.py (líneas 45-46) | Tablero | `True` si el tablero está lleno y no hay ganador | DF3 – Fin de la partida |
| `aplicar_jugada(jugada, simbolo)` | juego.py | Jugada y símbolo del jugador | Nada; actualiza `partida` (tablero, turno o resultado) usando las funciones de game_logic.py | DF1 y DF3 |
| `crear_servidor_tcp(red, puerto)` | server.py | Diccionario `red` y puerto | Nada (lanza `OSError` si no puede abrir el puerto) | Modo en red |
| `aceptar_cliente(red)` | server.py | Diccionario `red` | `True` si un cliente se conectó; `False` si aún no | Modo en red |
| `cerrar_conexion(red)` | server.py | Diccionario `red` | Nada; cierra los sockets | Modo en red |
| `conectar_cliente(red, ip, puerto)` | client.py | Diccionario `red`, IP y puerto | `True` si se conectó; `False` si falló | Modo en red |
| `enviar_mensaje(red, mensaje)` | client.py | Diccionario `red` y mensaje (texto) | Nada | Modo en red |
| `recibir_mensajes(red)` | client.py | Diccionario `red` | Lista de mensajes recibidos (puede estar vacía) o `None` si el otro jugador se desconectó | Modo en red |

La lógica del juego está solo en `game_logic.py`: el jugador local, el anfitrión y el cliente usan las mismas funciones, sin repetir código.

## 8. Cambios desde la Fase 3

| Fase 3 | Fase 4 |
|---|---|
| `juego.py` solo contenía el menú principal. | `juego.py` contiene el menú, la partida completa y la interfaz gráfica con Pygame. |
| `game_logic.py` validaba jugadas y determinaba el resultado. | `game_logic.py` organiza la lógica en funciones con una sola tarea cada una, sin `input` ni `print`, y `juego.py` las importa. |
| No había forma de jugar una partida completa. | Se puede jugar una partida completa en modo local, con turnos, ganador, empate y reinicio. |
| `server.py` y `client.py` estaban reservados. | `server.py` y `client.py` implementan la conexión TCP para jugar en red entre dos computadores. |
| El estado del juego no estaba definido. | El tablero se guarda en una lista y el estado de la partida en el diccionario `partida`. |
| El juego no se había probado en las máquinas virtuales. | El modo en red se probó entre dos máquinas virtuales de VirtualBox y se verificó con `ping`, `tasklist` y `netstat`. |

El video demostrativo (menos de 5 minutos) muestra el juego funcionando, la partida multijugador entre las dos máquinas virtuales y la verificación con comandos. Participan todos los integrantes del equipo.

## 9. Declaración de autoría

Los integrantes del equipo declaramos que este proyecto ha sido desarrollado de manera colaborativa, tomando como base los diagramas de flujo elaborados durante la Fase 2 del proyecto integrador.

Reconocemos la importancia de respetar la propiedad intelectual y de atribuir correctamente las herramientas y recursos utilizados. Cada integrante participa en el desarrollo, revisión y comprensión del código implementado.

## 10. Créditos y herramientas utilizadas

- Lenguaje de programación: Python.
- Librería gráfica: Pygame.
- Diseño de algoritmos: RAPTOR.
- Editor de código: Visual Studio Code.
- Máquinas virtuales para probar el modo en red: VirtualBox.
- Control de versiones: GitHub.
- Inteligencia artificial: ChatGPT (OpenAI) y Claude (Anthropic), usados como herramientas de apoyo para organizar el repositorio, elaborar la documentación y orientarnos en programación. El equipo revisa, comprende y adapta las propuestas antes de incorporarlas al proyecto.

## 11. Licencia

Este proyecto utiliza la licencia de código abierto MIT. Para conocer los términos de uso, modificación y distribución, consultar el archivo `LICENSE` incluido en este repositorio.

---

*Universidad Internacional del Ecuador (UIDE) · Proyecto Integrador · Juego: Tres en Raya*


## Software desarrollado: Pong Clásico en Python (Pygame)

## Integrantes
- Ismael Sebastian Torres Lozano

## Fecha
- 10 de diciembre de 2026

## Objetivo del sistema
Desarrollar un videojuego interactivo de Ping-Pong en Python utilizando la librería Pygame, aplicando variables, estructuras condicionales (`if / elif / else`) y bucles (`while` y `for`), para demostrar cómo la programación permite crear soluciones digitales interactivas y accesibles.

## Descripción de funcionalidades
- **Pantalla principal estilo Atari:** Al abrir el programa, muestra el título, los controles de ambos jugadores y la instrucción para comenzar presionando **ESPACIO** sin iniciar la partida de inmediato.
- **Modo de dos jugadores:** El Jugador 1 se mueve con las teclas **W** y **S**, y el Jugador 2 con las teclas de **Flecha Arriba** y **Flecha Abajo**, respetando los límites de la ventana (`800x500`).
- **Movimiento y rebote de la pelota:** La pelota avanza en cada fotograma, rebota contra los bordes superior e inferior y cambia de dirección horizontal al golpear cada paleta.
- **Marcador y condición de victoria:** Suma puntos cuando la pelota sale por los lados izquierdo o derecho y declara ganador al primer jugador en alcanzar **5 puntos**.
- **Reinicio y regreso al menú:** Al finalizar la partida, permite volver a jugar presionando la tecla **R** o regresar a la pantalla principal presionando **ESC**.
# Juego de ping-pong


## Parámetros y reglas base
- **Tablero:** `800 x 500`
- **Paletas:** altura `80`, posición vertical inicial `y = 210`, límites verticales `0` a `420`
- **Pelota:** posición inicial `(400, 250)`, límites verticales `0` a `490`
- **Puntaje:** anotación al cruzar los bordes laterales, reinicio al centro `(400, 250)` y victoria al alcanzar la meta configurada (`5` puntos)

## Módulos de lógica (RAPTOR)
| Módulo | Archivo | Responsabilidad |
| :--- | :--- | :--- |
| Controles Jugador 1 | `paleta1.rap` | Movimiento vertical con `"W"` / `"S"` y ajuste dentro de `0`–`420` |
| Controles Jugador 2 | `paleta2.rap` | Movimiento vertical con `"UP"` / `"DOWN"` y ajuste dentro de `0`–`420` |
| Física y colisiones | `ball.rap` | Actualización de `ball_x` y `ball_y`, rebote superior/inferior y colisión con paletas |
| Puntaje y victoria | `puntuación.rap` | Suma de puntos por salida lateral, reinicio al centro y verificación de ganador |

## Próximos pasos
- Documentar diagramas de casos de uso y arquitectura modular en capas.
- Implementar el juego en Python.

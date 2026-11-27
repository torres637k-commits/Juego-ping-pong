# Juego-ping-pong
Juego 2D basado en el clasico juego de atari ping pong
# Juego de ping-pong

Juego 2D basado en el clásico **Atari Pong**, diseñado primero de forma modular mediante diagramas de flujo en **RAPTOR** como base para su implementación en **Python**.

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

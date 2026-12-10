
## Software desarrollado: Pong Clásico en Python 

## Integrantes
- Ismael Sebastian Torres Lozano

## Fecha
- 10 de diciembre de 2026

## Objetivo del sistema
Desarrollar un videojuego interactivo de Ping-Pong en Python utilizando la librería Pygame, aplicando estructuras condicionales (`if / elif / else`) y bucles (`while` y `for`), para demostrar cómo la programación permite crear soluciones digitales interactivas y accesibles.

## Descripción de funcionalidades
- **Pantalla principal estilo Atari:** Al abrir el programa, muestra el título, los controles de ambos jugadores y la instrucción para comenzar presionando **ESPACIO** sin iniciar la partida de inmediato.
- **Modo de dos jugadores:** El Jugador 1 se mueve con las teclas **W** y **S**, y el Jugador 2 con las teclas de **Flecha Arriba** y **Flecha Abajo**, respetando los límites de la ventana (`800x500`).
- **Movimiento y rebote de la pelota:** La pelota avanza en cada fotograma, rebota contra los bordes superior e inferior y cambia de dirección horizontal al golpear cada paleta.
- **Marcador y condición de victoria:** Suma puntos cuando la pelota sale por los lados izquierdo o derecho y declara ganador al primer jugador en alcanzar **5 puntos**.
- **Reinicio y regreso al menú:** Al finalizar la partida, permite volver a jugar presionando la tecla **R** o regresar a la pantalla principal presionando **ESC**.

import pygame

# Inicializamos pygame y creamos la ventana de 800x500
pygame.init()
ventana = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Juego de ping-pong")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 36)
fuente_pequena = pygame.font.SysFont(None, 24)

# Posiciones iniciales de las paletas (alto de 80, limite inferior en 420)
p1_x = 20
p1_y = 210

p2_x = 770
p2_y = 210

# Posicion y velocidad inicial de la pelota (centro en 400, 250)
ball_x = 400
ball_y = 250
vel_x = 5
vel_y = 5

# Marcador y control del juego
puntos_p1 = 0
puntos_p2 = 0
ganador = ""
jugando = True

# Bucle principal del juego: se repite mientras 'jugando' sea True
while jugando:
    # 1. Revisar eventos (cerrar ventana o reiniciar con R cuando haya ganador)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r and ganador != "":
                p1_y = 210
                p2_y = 210
                ball_x = 400
                ball_y = 250
                vel_x = 5
                vel_y = 5
                puntos_p1 = 0
                puntos_p2 = 0
                ganador = ""

    teclas = pygame.key.get_pressed()

    # Solo movemos cosas y sumamos puntos si aun no hay ganador
    if ganador == "":
        # 2. Movimiento de la paleta 1 (teclas W y S) con limites de 0 a 420
        if teclas[pygame.K_w]:
            p1_y = p1_y - 7
        elif teclas[pygame.K_s]:
            p1_y = p1_y + 7

        if p1_y < 0:
            p1_y = 0
        elif p1_y > 420:
            p1_y = 420

        # 3. Movimiento de la paleta 2 (flechas arriba y abajo) con limites de 0 a 420
        if teclas[pygame.K_UP]:
            p2_y = p2_y - 7
        elif teclas[pygame.K_DOWN]:
            p2_y = p2_y + 7

        if p2_y < 0:
            p2_y = 0
        elif p2_y > 420:
            p2_y = 420

        # 4. Avanzar la pelota
        ball_x = ball_x + vel_x
        ball_y = ball_y + vel_y

        # Rebote arriba y abajo (limite vertical de 0 a 490)
        if ball_y < 0:
            ball_y = 0
            vel_y = vel_y * -1
        elif ball_y > 490:
            ball_y = 490
            vel_y = vel_y * -1

        # Rebote con la paleta 1 (izquierda)
        if ball_x <= p1_x + 10 and ball_x >= p1_x:
            if ball_y + 10 >= p1_y and ball_y <= p1_y + 80:
                ball_x = p1_x + 10
                vel_x = vel_x * -1

        # Rebote con la paleta 2 (derecha)
        if ball_x + 10 >= p2_x and ball_x + 10 <= p2_x + 10:
            if ball_y + 10 >= p2_y and ball_y <= p2_y + 80:
                ball_x = p2_x - 10
                vel_x = vel_x * -1

        # 5. Puntaje si la pelota sale por la izquierda o por la derecha
        if ball_x < 0:
            puntos_p2 = puntos_p2 + 1
            ball_x = 400
            ball_y = 250
            vel_x = 5
        elif ball_x > 800:
            puntos_p1 = puntos_p1 + 1
            ball_x = 400
            ball_y = 250
            vel_x = -5

        # 6. Revisar si alguien llego a 5 puntos
        if puntos_p1 == 5:
            ganador = "Jugador 1"
        elif puntos_p2 == 5:
            ganador = "Jugador 2"

    # 7. Dibujar todo en pantalla
    ventana.fill((0, 0, 0))  # Fondo negro
    pygame.draw.rect(ventana, (255, 255, 255), (p1_x, p1_y, 10, 80))
    pygame.draw.rect(ventana, (255, 255, 255), (p2_x, p2_y, 10, 80))
    pygame.draw.rect(ventana, (255, 255, 255), (ball_x, ball_y, 10, 10))

    marcador = fuente.render(f"{puntos_p1}   -   {puntos_p2}", True, (255, 255, 255))
    ventana.blit(marcador, (365, 20))

    if ganador != "":
        texto_gana = fuente.render(f"Gana {ganador}", True, (255, 255, 255))
        ventana.blit(texto_gana, (315, 220))

        texto_reiniciar = fuente_pequena.render(
            "Presiona R para reiniciar", True, (255, 255, 255)
        )
        ventana.blit(texto_reiniciar, (295, 265))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
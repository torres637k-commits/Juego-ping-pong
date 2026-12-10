import pygame

# Iniciamos pygame y creamos la ventana de 800x500
pygame.init()
ventana = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Pong Clasico")
reloj = pygame.time.Clock()

# Fuentes de texto
fuente_grande = pygame.font.SysFont(None, 60)
fuente_mediana = pygame.font.SysFont(None, 32)
fuente_pequena = pygame.font.SysFont(None, 24)

# Variables de la pantalla: "inicio" o "jugando"
pantalla = "inicio"

# Posiciones de las paletas (alto 80, limite inferior 420)
p1_x = 20
p1_y = 210

p2_x = 770
p2_y = 210

# Posicion y velocidad de la pelota
ball_x = 400
ball_y = 250
vel_x = 5
vel_y = 5

# Marcador y ganador
puntos_p1 = 0
puntos_p2 = 0
ganador = ""

# Bucle principal del programa
jugando = True
while jugando:
    # Revisar eventos (cerrar ventana o teclas presionadas)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

        if evento.type == pygame.KEYDOWN:
            # Si estamos en la pantalla de inicio y presionan ESPACIO, empieza el juego
            if pantalla == "inicio" and evento.key == pygame.K_SPACE:
                pantalla = "jugando"

            # Si ya hay ganador y presionan R, reiniciamos la partida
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

            # Si ya hay ganador y presionan ESC, volvemos a la pantalla principal
            if evento.key == pygame.K_ESCAPE and ganador != "":
                p1_y = 210
                p2_y = 210
                ball_x = 400
                ball_y = 250
                vel_x = 5
                vel_y = 5
                puntos_p1 = 0
                puntos_p2 = 0
                ganador = ""
                pantalla = "inicio"

    # --- PANTALLA DE INICIO (ESTILO ATARI) ---
    if pantalla == "inicio":
        ventana.fill((0, 0, 0))  # Fondo negro

        titulo = fuente_grande.render("ATARI PONG", True, (255, 255, 255))
        ventana.blit(titulo, (265, 90))

        subtitulo = fuente_pequena.render("PRIMERO EN LLEGAR A 5 PUNTOS GANA", True, (200, 200, 200))
        ventana.blit(subtitulo, (245, 155))

        controles1 = fuente_mediana.render("Jugador 1: teclas W y S", True, (255, 255, 255))
        ventana.blit(controles1, (260, 220))

        controles2 = fuente_mediana.render("Jugador 2: flechas Arriba y Abajo", True, (255, 255, 255))
        ventana.blit(controles2, (220, 260))

        iniciar = fuente_mediana.render("Presiona ESPACIO para jugar", True, (255, 255, 255))
        ventana.blit(iniciar, (245, 350))

    # --- PANTALLA DEL JUEGO ---
    elif pantalla == "jugando":
        teclas = pygame.key.get_pressed()

        # Solo movemos paletas y pelota si todavia no hay ganador
        if ganador == "":
            # Mover paleta 1 (W y S)
            if teclas[pygame.K_w]:
                p1_y = p1_y - 7
            elif teclas[pygame.K_s]:
                p1_y = p1_y + 7

            if p1_y < 0:
                p1_y = 0
            elif p1_y > 420:
                p1_y = 420

            # Mover paleta 2 (flechas arriba y abajo)
            if teclas[pygame.K_UP]:
                p2_y = p2_y - 7
            elif teclas[pygame.K_DOWN]:
                p2_y = p2_y + 7

            if p2_y < 0:
                p2_y = 0
            elif p2_y > 420:
                p2_y = 420

            # Mover pelota
            ball_x = ball_x + vel_x
            ball_y = ball_y + vel_y

            # Rebote arriba y abajo
            if ball_y < 0:
                ball_y = 0
                vel_y = vel_y * -1
            elif ball_y > 490:
                ball_y = 490
                vel_y = vel_y * -1

            # Rebote con paleta 1 (izquierda)
            if ball_x <= p1_x + 10 and ball_x >= p1_x:
                if ball_y + 10 >= p1_y and ball_y <= p1_y + 80:
                    ball_x = p1_x + 10
                    vel_x = vel_x * -1

            # Rebote con paleta 2 (derecha)
            if ball_x + 10 >= p2_x and ball_x + 10 <= p2_x + 10:
                if ball_y + 10 >= p2_y and ball_y <= p2_y + 80:
                    ball_x = p2_x - 10
                    vel_x = vel_x * -1

            # Sumar puntos si sale por izquierda o derecha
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

            # Revisar si alguien llego a 5 puntos
            if puntos_p1 == 5:
                ganador = "Jugador 1"
            elif puntos_p2 == 5:
                ganador = "Jugador 2"

        # Dibujar fondo y elementos del juego
        ventana.fill((0, 0, 0))

        # Linea central con un bucle for sencillo
        for y in range(10, 490, 30):
            pygame.draw.rect(ventana, (100, 100, 100), (398, y, 4, 15))

        pygame.draw.rect(ventana, (255, 255, 255), (p1_x, p1_y, 10, 80))
        pygame.draw.rect(ventana, (255, 255, 255), (p2_x, p2_y, 10, 80))
        pygame.draw.rect(ventana, (255, 255, 255), (ball_x, ball_y, 10, 10))

        marcador = fuente_mediana.render(f"{puntos_p1}   -   {puntos_p2}", True, (255, 255, 255))
        ventana.blit(marcador, (365, 20))

        if ganador != "":
            texto_gana = fuente_mediana.render(f"Gana {ganador}", True, (255, 255, 255))
            ventana.blit(texto_gana, (335, 200))

            texto_reiniciar = fuente_pequena.render("Presiona R para jugar de nuevo", True, (255, 255, 255))
            ventana.blit(texto_reiniciar, (285, 240))

            texto_menu = fuente_pequena.render("Presiona ESC para volver al inicio", True, (200, 200, 200))
            ventana.blit(texto_menu, (275, 270))

    # Actualizar la ventana y mantener 60 cuadros por segundo
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()

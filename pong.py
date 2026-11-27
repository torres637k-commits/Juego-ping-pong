import pygame

ANCHO = 800
ALTO = 500
ALTO_PALETA = 80
LIMITE_INFERIOR_PALETA = ALTO - ALTO_PALETA  # 420
LIMITE_INFERIOR_PELOTA = ALTO - 10           # 490
PUNTOS_GANAR = 5


def mover_paleta(y_actual: int, direccion: int, velocidad: int = 8) -> int:
    """Equivalente a paleta1.rap / paleta2.rap: mueve y mantiene en [0, 420]."""
    nueva_y = y_actual + direccion * velocidad
    if nueva_y < 0:
        return 0
    if nueva_y > LIMITE_INFERIOR_PALETA:
        return LIMITE_INFERIOR_PALETA
    return nueva_y


def actualizar_pelota(ball_x: int, ball_y: int, vel_x: int, vel_y: int, p1_y: int, p2_y: int):
    """Equivalente a ball.rap: avanza, rebota arriba/abajo y colisiona con paletas."""
    ball_x += vel_x
    ball_y += vel_y

    if ball_y < 0 or ball_y > LIMITE_INFERIOR_PELOTA:
        vel_y *= -1

    golpea_p1 = ball_x <= 30 and p1_y <= ball_y <= p1_y + ALTO_PALETA
    golpea_p2 = ball_x >= 760 and p2_y <= ball_y <= p2_y + ALTO_PALETA

    if golpea_p1 or golpea_p2:
        vel_x *= -1

    return ball_x, ball_y, vel_x, vel_y


def actualizar_puntaje(ball_x: int, ball_y: int, score_p1: int, score_p2: int):
    """Equivalente a puntuación.rap: suma punto, reinicia al centro y revisa ganador."""
    if ball_x < 0:
        score_p2 += 1
        ball_x, ball_y = 400, 250
    elif ball_x > ANCHO:
        score_p1 += 1
        ball_x, ball_y = 400, 250

    ganador = None
    if score_p1 >= PUNTOS_GANAR:
        ganador = "Jugador 1"
    elif score_p2 >= PUNTOS_GANAR:
        ganador = "Jugador 2"

    return ball_x, ball_y, score_p1, score_p2, ganador


def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Juego de ping-pong")
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont(None, 36)

    p1_y = 210
    p2_y = 210
    ball_x, ball_y = 400, 250
    vel_x, vel_y = 5, -5
    score_p1 = 0
    score_p2 = 0
    ganador = None

    corriendo = True
    while corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                corriendo = False

        teclas = pygame.key.get_pressed()
        dir_p1 = (-1 if teclas[pygame.K_w] else 0) + (1 if teclas[pygame.K_s] else 0)
        dir_p2 = (-1 if teclas[pygame.K_UP] else 0) + (1 if teclas[pygame.K_DOWN] else 0)

        if not ganador:
            p1_y = mover_paleta(p1_y, dir_p1)
            p2_y = mover_paleta(p2_y, dir_p2)
            ball_x, ball_y, vel_x, vel_y = actualizar_pelota(
                ball_x, ball_y, vel_x, vel_y, p1_y, p2_y
            )
            ball_x, ball_y, score_p1, score_p2, ganador = actualizar_puntaje(
                ball_x, ball_y, score_p1, score_p2
            )

        pantalla.fill((0, 0, 0))
        pygame.draw.rect(pantalla, (255, 255, 255), (20, p1_y, 10, ALTO_PALETA))
        pygame.draw.rect(pantalla, (255, 255, 255), (770, p2_y, 10, ALTO_PALETA))
        pygame.draw.rect(pantalla, (255, 255, 255), (ball_x, ball_y, 10, 10))

        marcador = fuente.render(f"{score_p1}   -   {score_p2}", True, (255, 255, 255))
        pantalla.blit(marcador, (ANCHO // 2 - marcador.get_width() // 2, 20))

        if ganador:
            texto_ganador = fuente.render(f"Gana {ganador}", True, (255, 255, 255))
            pantalla.blit(
                texto_ganador,
                (ANCHO // 2 - texto_ganador.get_width() // 2, ALTO // 2 - 20),
            )

        pygame.display.flip()
        reloj.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
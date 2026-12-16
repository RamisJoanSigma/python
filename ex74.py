import pygame

pygame.init()
pantalla = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Arkanoid")
rellotge = pygame.time.Clock()

def nou_joc():
    pala = pygame.Rect(250, 470, 100, 15)
    pilota = pygame.Rect(295, 440, 12, 12)
    maons = []
    for fila in range(5):
        for col in range(10):
            maons.append(pygame.Rect(col * 60 + 2, fila * 25 + 40, 56, 20))
    return pala, pilota, maons

pala, pilota, maons = nou_joc()
dx = 4
dy = -4
jugant = False
punts = 0
font = pygame.font.Font(None, 30)

sortir = False
while not sortir:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sortir = True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            jugant = True

    tecles = pygame.key.get_pressed()
    if tecles[pygame.K_LEFT] and pala.left > 0:
        pala.x = pala.x - 7
    if tecles[pygame.K_RIGHT] and pala.right < 600:
        pala.x = pala.x + 7

    if jugant:
        pilota.x = pilota.x + dx
        pilota.y = pilota.y + dy
        if pilota.left <= 0 or pilota.right >= 600:
            dx = -dx
        if pilota.top <= 0:
            dy = -dy
        if pilota.colliderect(pala):
            dy = -abs(dy)
        for m in maons:
            if pilota.colliderect(m):
                maons.remove(m)
                dy = -dy
                punts = punts + 10
                break
        if pilota.bottom >= 500 or len(maons) == 0:
            pala, pilota, maons = nou_joc()
            dx = 4
            dy = -4
            jugant = False
            punts = 0
    else:
        pilota.x = pala.x + 44
        pilota.y = 440

    pantalla.fill((0, 0, 0))
    pygame.draw.rect(pantalla, (255, 255, 255), pala)
    pygame.draw.ellipse(pantalla, (255, 255, 0), pilota)
    for m in maons:
        pygame.draw.rect(pantalla, (200, 50, 50), m)
    text = font.render("Punts: " + str(punts), True, (255, 255, 255))
    pantalla.blit(text, (10, 8))
    if not jugant:
        text2 = font.render("Pitja espai per comencar", True, (255, 255, 255))
        pantalla.blit(text2, (180, 300))
    pygame.display.flip()
    rellotge.tick(60)

pygame.quit()

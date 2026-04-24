import pygame
from ball import Ball

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Moving Ball")

ball = Ball()

running = True
while running:
    screen.fill((255, 255, 255))

    keys = pygame.key.get_pressed()
    ball.move(
        [keys[pygame.K_LEFT], keys[pygame.K_RIGHT],
         keys[pygame.K_UP], keys[pygame.K_DOWN]],
        500, 500
    )

    pygame.draw.circle(screen, (255, 0, 0), (ball.x, ball.y), ball.radius)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    pygame.time.delay(100)

pygame.quit()
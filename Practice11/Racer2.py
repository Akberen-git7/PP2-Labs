import pygame, sys, random
from pygame.locals import *

pygame.init()

# ---------- SETTINGS ----------
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Upgrade")

clock = pygame.time.Clock()

# ---------- COLORS ----------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# coin түстері (weight бойынша)
GOLD = (255, 215, 0)     # 1 point
SILVER = (192, 192, 192) # 2 points
BRONZE = (205, 127, 50)  # 3 points

# ---------- FONT ----------
font = pygame.font.SysFont("Arial", 25)

# ---------- PLAYER ----------
player = pygame.Rect(180, 500, 40, 80)

# ---------- ENEMY ----------
enemy = pygame.Rect(random.randint(0, 360), 0, 40, 80)
enemy_speed = 5

# ---------- COINS ----------
coins = []  # [rect, weight]
coin_timer = 0
score = 0

# ---------- GAME LOOP ----------
while True:
    clock.tick(60)
    screen.fill(WHITE)

    # EVENTS
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # CONTROL
    keys = pygame.key.get_pressed()
    if keys[K_LEFT] and player.left > 0:
        player.x -= 5
    if keys[K_RIGHT] and player.right < WIDTH:
        player.x += 5

    # ---------- ENEMY MOVE ----------
    enemy.y += enemy_speed
    if enemy.y > HEIGHT:
        enemy.y = 0
        enemy.x = random.randint(0, 360)

    # ---------- COIN SPAWN ----------
    coin_timer += 1
    if coin_timer > 40:
        x = random.randint(0, 370)
        weight = random.choice([1, 2, 3])  # әртүрлі салмақ
        coin_rect = pygame.Rect(x, 0, 20, 20)
        coins.append([coin_rect, weight])
        coin_timer = 0

    # ---------- COIN MOVE ----------
    for coin in coins:
        coin[0].y += 4

    # ---------- COIN COLLISION ----------
    for coin in coins[:]:
        if player.colliderect(coin[0]):
            score += coin[1]   # weight қосылады
            coins.remove(coin)

    # ---------- SPEED INCREASE ----------
    if score >= 5:   # N = 5
        enemy_speed = 8
    if score >= 10:
        enemy_speed = 12

    # ---------- ENEMY COLLISION ----------
    if player.colliderect(enemy):
        screen.fill(RED)
        text = font.render("GAME OVER", True, BLACK)
        screen.blit(text, (130, 250))
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
        sys.exit()

    # ---------- DRAW PLAYER ----------
    pygame.draw.rect(screen, BLACK, player)

    # ---------- DRAW ENEMY ----------
    pygame.draw.rect(screen, RED, enemy)

    # ---------- DRAW COINS ----------
    for coin in coins:
        rect, weight = coin

        # weight бойынша түс
        if weight == 1:
            color = GOLD
        elif weight == 2:
            color = SILVER
        else:
            color = BRONZE

        pygame.draw.circle(screen, color, (rect.x+10, rect.y+10), 10)

    # ---------- SCORE ----------
    text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(text, (250, 10))

    pygame.display.update()
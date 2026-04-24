import pygame, sys, random

pygame.init()

# ---------- SETTINGS ----------
WIDTH, HEIGHT = 400, 400
CELL = 20  # тор өлшемі
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()

# ---------- COLORS ----------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# ---------- FONT ----------
font = pygame.font.SysFont("Arial", 20)

# ---------- SNAKE ----------
snake = [(200, 200)]  # snake координаттары
direction = (CELL, 0)  # бастапқы бағыт

# ---------- FOOD ----------
def spawn_food():
    """Snake үстіне түспейтін random food генерация"""
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)
        if (x, y) not in snake:
            return (x, y)

food = spawn_food()

# ---------- GAME VARIABLES ----------
score = 0
level = 1
speed = 7

# ---------- GAME LOOP ----------
while True:
    clock.tick(speed)
    screen.fill(WHITE)

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # басқару
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = (0, -CELL)
            if event.key == pygame.K_DOWN:
                direction = (0, CELL)
            if event.key == pygame.K_LEFT:
                direction = (-CELL, 0)
            if event.key == pygame.K_RIGHT:
                direction = (CELL, 0)

    # ---------- MOVE SNAKE ----------
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, head)

    # ---------- WALL COLLISION ----------
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        screen.fill(RED)
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
        sys.exit()

    # ---------- SELF COLLISION ----------
    if head in snake[1:]:
        screen.fill(RED)
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
        sys.exit()

    # ---------- FOOD ----------
    if head == food:
        score += 1
        food = spawn_food()

        # LEVEL SYSTEM (әр 3 food сайын)
        if score % 3 == 0:
            level += 1
            speed += 2   # жылдамдық өседі
    else:
        snake.pop()  # тамақ жемесе → қысқарады

    # ---------- DRAW SNAKE ----------
    for part in snake:
        pygame.draw.rect(screen, GREEN, (*part, CELL, CELL))

    # ---------- DRAW FOOD ----------
    pygame.draw.rect(screen, RED, (*food, CELL, CELL))

    # ---------- DRAW SCORE ----------
    text = font.render(f"Score: {score}  Level: {level}", True, BLACK)
    screen.blit(text, (10, 10))

    pygame.display.update()
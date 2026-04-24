import pygame, sys, random

pygame.init()

# ---------- SETTINGS ----------
WIDTH, HEIGHT = 400, 400
CELL = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Upgrade")

clock = pygame.time.Clock()

# ---------- COLORS ----------
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
GOLD = (255, 215, 0)
BLUE = (0, 0, 255)

# ---------- FONT ----------
font = pygame.font.SysFont("Arial", 20)

# ---------- SNAKE ----------
snake = [(200, 200)]
direction = (CELL, 0)

# ---------- FOOD ----------
# food: (x, y, weight, timer)
def spawn_food():
    """Snake үстіне түспейтін food"""
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)
        if (x, y) not in snake:
            weight = random.choice([1, 2, 3])
            timer = 100  # қанша frame тұрады
            return [x, y, weight, timer]

food = spawn_food()

# ---------- GAME VARIABLES ----------
score = 0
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

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = (0, -CELL)
            if event.key == pygame.K_DOWN:
                direction = (0, CELL)
            if event.key == pygame.K_LEFT:
                direction = (-CELL, 0)
            if event.key == pygame.K_RIGHT:
                direction = (CELL, 0)

    # ---------- MOVE ----------
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, head)

    # ---------- WALL COLLISION ----------
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        pygame.quit()
        sys.exit()

    # ---------- SELF COLLISION ----------
    if head in snake[1:]:
        pygame.quit()
        sys.exit()

    # ---------- FOOD TIMER ----------
    food[3] -= 1  # уақыт азаяды

    if food[3] <= 0:
        food = spawn_food()  # жоғалып, жаңасы шығады

    # ---------- EAT FOOD ----------
    if head[0] == food[0] and head[1] == food[1]:
        score += food[2]  # weight қосылады
        food = spawn_food()
    else:
        snake.pop()

    # ---------- DRAW SNAKE ----------
    for part in snake:
        pygame.draw.rect(screen, GREEN, (*part, CELL, CELL))

    # ---------- DRAW FOOD ----------
    x, y, weight, timer = food

    # weight бойынша түс
    if weight == 1:
        color = RED
    elif weight == 2:
        color = GOLD
    else:
        color = BLUE

    pygame.draw.rect(screen, color, (x, y, CELL, CELL))

    # ---------- SCORE ----------
    text = font.render(f"Score: {score}", True, (0,0,0))
    screen.blit(text, (10, 10))

    pygame.display.update()
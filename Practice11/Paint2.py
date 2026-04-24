import pygame
import sys

pygame.init()

# -------- SCREEN ----------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint Lab")

# -------- COLORS ----------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)

# -------- SETTINGS ----------
screen.fill(WHITE)
clock = pygame.time.Clock()

color = BLACK   # current color
mode = "square" # default shape

start_pos = None  # mouse басылған жер

# -------- FUNCTIONS ----------

def draw_square(surface, color, start, end):
    """Квадрат сызу"""
    size = min(abs(end[0]-start[0]), abs(end[1]-start[1]))
    rect = pygame.Rect(start[0], start[1], size, size)
    pygame.draw.rect(surface, color, rect, 2)


def draw_right_triangle(surface, color, start, end):
    """Тікбұрышты үшбұрыш"""
    points = [
        start,
        (start[0], end[1]),
        (end[0], end[1])
    ]
    pygame.draw.polygon(surface, color, points, 2)


def draw_equilateral_triangle(surface, color, start, end):
    """Теңқабырғалы үшбұрыш"""
    width = end[0] - start[0]
    height = end[1] - start[1]

    points = [
        (start[0] + width // 2, start[1]),  # top
        (start[0], start[1] + height),      # left
        (start[0] + width, start[1] + height) # right
    ]
    pygame.draw.polygon(surface, color, points, 2)


def draw_rhombus(surface, color, start, end):
    """Ромб"""
    cx = (start[0] + end[0]) // 2
    cy = (start[1] + end[1]) // 2

    points = [
        (cx, start[1]),  # top
        (end[0], cy),    # right
        (cx, end[1]),    # bottom
        (start[0], cy)   # left
    ]
    pygame.draw.polygon(surface, color, points, 2)


# -------- GAME LOOP ----------
drawing = False

while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # -------- MOUSE DOWN ----------
        if event.type == pygame.MOUSEBUTTONDOWN:
            start_pos = event.pos
            drawing = True

        # -------- MOUSE UP ----------
        if event.type == pygame.MOUSEBUTTONUP:
            end_pos = event.pos
            drawing = False

            # Таңдалған фигураны салу
            if mode == "square":
                draw_square(screen, color, start_pos, end_pos)

            elif mode == "right_triangle":
                draw_right_triangle(screen, color, start_pos, end_pos)

            elif mode == "equilateral_triangle":
                draw_equilateral_triangle(screen, color, start_pos, end_pos)

            elif mode == "rhombus":
                draw_rhombus(screen, color, start_pos, end_pos)

        # -------- KEY CONTROL ----------
        if event.type == pygame.KEYDOWN:

            # Фигура таңдау
            if event.key == pygame.K_1:
                mode = "square"
            if event.key == pygame.K_2:
                mode = "right_triangle"
            if event.key == pygame.K_3:
                mode = "equilateral_triangle"
            if event.key == pygame.K_4:
                mode = "rhombus"

            # Түс таңдау
            if event.key == pygame.K_r:
                color = RED
            if event.key == pygame.K_g:
                color = GREEN
            if event.key == pygame.K_b:
                color = BLUE
            if event.key == pygame.K_k:
                color = BLACK

            # Тазалау
            if event.key == pygame.K_c:
                screen.fill(WHITE)

    pygame.display.update()
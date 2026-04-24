import pygame, sys

pygame.init()

# ---------- SETTINGS ----------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

clock = pygame.time.Clock()

# ---------- COLORS ----------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

current_color = BLACK
tool = "pen"   # pen, rect, circle, eraser

# ---------- VARIABLES ----------
drawing = False
start_pos = None

screen.fill(WHITE)

# ---------- GAME LOOP ----------
while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # ---------- MOUSE DOWN ----------
        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            start_pos = event.pos

        # ---------- MOUSE UP ----------
        if event.type == pygame.MOUSEBUTTONUP:
            drawing = False
            end_pos = event.pos

            # RECTANGLE
            if tool == "rect":
                pygame.draw.rect(screen, current_color,
                                 (*start_pos,
                                  end_pos[0]-start_pos[0],
                                  end_pos[1]-start_pos[1]), 2)

            # CIRCLE
            if tool == "circle":
                radius = int(((end_pos[0]-start_pos[0])**2 +
                              (end_pos[1]-start_pos[1])**2) ** 0.5)
                pygame.draw.circle(screen, current_color, start_pos, radius, 2)

        # ---------- KEY CONTROL ----------
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                tool = "pen"
            if event.key == pygame.K_2:
                tool = "rect"
            if event.key == pygame.K_3:
                tool = "circle"
            if event.key == pygame.K_4:
                tool = "eraser"

            # COLOR CHANGE
            if event.key == pygame.K_r:
                current_color = RED
            if event.key == pygame.K_g:
                current_color = GREEN
            if event.key == pygame.K_b:
                current_color = BLUE
            if event.key == pygame.K_k:
                current_color = BLACK

    # ---------- DRAW (PEN / ERASER) ----------
    if drawing:
        mouse_pos = pygame.mouse.get_pos()

        if tool == "pen":
            pygame.draw.circle(screen, current_color, mouse_pos, 3)

        if tool == "eraser":
            pygame.draw.circle(screen, WHITE, mouse_pos, 10)

    pygame.display.update()
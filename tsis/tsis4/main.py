import pygame
import json
from db import Database
from game import SnakeGame

pygame.init()

screen = pygame.display.set_mode((800, 600))
font = pygame.font.SysFont(None, 36)

db = Database()

def draw(text, y):
    img = font.render(text, True, (255,255,255))
    screen.blit(img, (250, y))

# ⭐ username input
def get_username():
    name = ""
    typing = True

    while typing:
        screen.fill((0,0,0))
        draw("Enter name: " + name, 250)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    typing = False
                elif e.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                    name += e.unicode
    return name


def leaderboard():
    data = db.get_top()

    while True:
        screen.fill((0,0,0))
        draw("LEADERBOARD", 50)

        y = 120
        for i, row in enumerate(data):
            draw(f"{i+1}. {row[0]} | {row[1]} | lvl {row[2]}", y)
            y += 40

        draw("Press ESC", 500)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                return


def menu():
    while True:
        screen.fill((0,0,0))
        draw("1. Play", 200)
        draw("2. Leaderboard", 250)
        draw("3. Quit", 300)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_1:
                    username = get_username()
                    game = SnakeGame(db, username)
                    game.run()

                if e.key == pygame.K_2:
                    leaderboard()

                if e.key == pygame.K_3:
                    exit()


if __name__ == "__main__":
    menu()
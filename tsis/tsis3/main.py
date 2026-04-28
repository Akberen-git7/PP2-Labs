import pygame
import sys
import os
from racer import Player, Enemy, Bonus
from ui import Button, draw_text
from persistence import add_score, get_top_scores, get_settings


pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Pro")
clock = pygame.time.Clock()

IMG_DIR = os.path.join(os.path.dirname(__file__), 'assets')
background = pygame.image.load(os.path.join(IMG_DIR, "road.png")).convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

def main_menu():
    user_name = "Player1" 
    while True:
        screen.fill((30, 30, 30))
        draw_text(screen, "RACER PRO", 50, WIDTH//2, 100, (255, 215, 0))
        
        btn_start = Button(100, 250, 200, 50, "START GAME", (0, 200, 0))
        btn_scores = Button(100, 320, 200, 50, "LEADERBOARD", (0, 100, 250))
        btn_exit = Button(100, 390, 200, 50, "EXIT", (200, 0, 0))
        
        for btn in [btn_start, btn_scores, btn_exit]:
            btn.draw(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_start.is_clicked(event.pos):
                    game_loop(user_name)
                if btn_scores.is_clicked(event.pos):
                    show_leaderboard()
                if btn_exit.is_clicked(event.pos):
                    pygame.quit(); sys.exit()
        
        pygame.display.update()

def game_loop(user_name):
    player = Player()
    enemies = pygame.sprite.Group([Enemy(5) for _ in range(2)])
    bonuses = pygame.sprite.Group([Bonus('coin'), Bonus('nitro')])
    
    score = 0
    game_speed = 5
    bg_y = 0 
    running = True
    
    while running:
        
        rel_y = bg_y % background.get_rect().height
        screen.blit(background, (0, rel_y - background.get_rect().height))
        if rel_y < HEIGHT:
            screen.blit(background, (0, rel_y))
        bg_y += game_speed

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
        
        
        game_speed += 0.002 
        player.move()
        enemies.update()
        for b in bonuses: b.update(game_speed)
        
        
        enemies.draw(screen)
        bonuses.draw(screen)
        screen.blit(player.image, player.rect)
        
        draw_text(screen, f"Score: {int(score)}", 25, 70, 30, (255, 255, 255))

        
        if pygame.sprite.spritecollideany(player, enemies):
            add_score(user_name, int(score))
            running = False 

        
        collected = pygame.sprite.spritecollide(player, bonuses, False)
        for b in collected:
            if b.type == 'coin': score += 10
            if b.type == 'nitro': game_speed += 2
            b.reset()

        pygame.display.update()
        clock.tick(60)

def show_leaderboard():
    waiting = True
    while waiting:
        screen.fill((20, 20, 20))
        draw_text(screen, "TOP 10 SCORES", 40, WIDTH//2, 50, (255, 215, 0))
        
        scores = get_top_scores()
        for i, entry in enumerate(scores):
            draw_text(screen, f"{i+1}. {entry['name']}: {entry['score']}", 25, WIDTH//2, 120 + i*35)
            
        btn_back = Button(100, 520, 200, 45, "BACK", (100, 100, 100))
        btn_back.draw(screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and btn_back.is_clicked(event.pos):
                waiting = False
        pygame.display.update()


if __name__ == "__main__":
    main_menu()
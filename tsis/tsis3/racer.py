import pygame
import random
import os

IMG_DIR = os.path.join(os.path.dirname(__file__), 'assets')
LANES = [65, 155, 245, 335] 


def load_and_trim(filename, width, height):
    path = os.path.join(IMG_DIR, filename)
    if not os.path.exists(path):
        
        surface = pygame.Surface((width, height))
        surface.fill((255, 0, 255)) 
        return surface
        
    image = pygame.image.load(path).convert_alpha()
    
    
    colorkey = image.get_at((0, 0))
    
    image.set_colorkey(colorkey)
    
    
    return pygame.transform.scale(image, (width, height))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        self.image = load_and_trim("player.png", 45, 85)
        self.rect = self.image.get_rect()
        self.rect.center = (LANES[1], 500)
        self.speed = 5

    def move(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] and self.rect.left > 50: self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < 350: self.rect.x += self.speed

class Enemy(pygame.sprite.Sprite):
    def __init__(self, speed):
        super().__init__()
        self.image = load_and_trim("enemy.png", 45, 85)
        self.rect = self.image.get_rect()
        self.speed = speed
        self.reset()

    def reset(self):
        self.rect.center = (random.choice(LANES), random.randint(-600, -100))

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > 600: self.reset()

class Bonus(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        self.type = type
        
        if type == 'coin': w, h = 35, 35
        elif type == 'nitro': w, h = 30, 50
        else: w, h = 30, 30
            
        self.image = load_and_trim(f"{type}.png", w, h)
        self.rect = self.image.get_rect()
        self.reset()

    def reset(self):
        self.rect.center = (random.choice(LANES), random.randint(-1000, -200))

    def update(self, speed):
        self.rect.y += speed
        if self.rect.top > 600: self.reset()


class Hazard(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        self.image = load_and_trim("hazard.png", 120, 50) 
        self.rect = self.image.get_rect()
        self.reset()
        
    def reset(self):
        
        self.rect.center = (random.choice(LANES), random.randint(-800, -400))
        
    def update(self, speed):
        self.rect.y += speed
        if self.rect.top > 600: self.reset()
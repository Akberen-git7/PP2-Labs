import pygame
import datetime

class MickeyClock:
    def __init__(self, screen):
        self.screen = screen
        self.center = (300, 300)
        self.hand_img = pygame.image.load("mickeys_clock/images/mickey_hand.png")
        self.hand_img = pygame.transform.scale(self.hand_img, (10, 200))

    def draw(self):
        now = datetime.datetime.now()
        minutes = now.minute
        seconds = now.second

        min_angle = -minutes * 6
        sec_angle = -seconds * 6

        min_hand = pygame.transform.rotate(self.hand_img, min_angle)
        sec_hand = pygame.transform.rotate(self.hand_img, sec_angle)

        min_rect = min_hand.get_rect(center=self.center)
        sec_rect = sec_hand.get_rect(center=self.center)

        self.screen.blit(min_hand, min_rect)
        self.screen.blit(sec_hand, sec_rect)
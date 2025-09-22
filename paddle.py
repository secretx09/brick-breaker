import pygame
from pygame.sprite import Sprite

class Paddle(Sprite):
    def __init__(self, game):
        super().__init__()
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = game.settings
        self.color = "Green"
        self.width = self.settings.paddle_width
        self.height = self.settings.paddle_height
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 10
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def draw(self):
        pygame.draw.rect(self.screen, self.color, self.rect)

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.paddle_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.paddle_speed
        
        self.rect.x = self.x
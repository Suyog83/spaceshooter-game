import pygame

# Constants
BULLET_SPEED = 10

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y
        self.speedx = 0
        self.speedy = -BULLET_SPEED  # Default upward movement for player bullets
        self.damage = 1  # Default damage value

    def update(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        # Remove bullet if it goes off screen
        if self.rect.bottom < 0 or self.rect.top > pygame.display.get_surface().get_height():
            self.kill()
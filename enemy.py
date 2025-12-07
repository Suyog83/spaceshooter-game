import pygame

# Constants
ENEMY_TYPE_1_SPEED = 3
ENEMY_TYPE_2_SPEED = 2
ENEMY_TYPE_3_SPEED = 1

ENEMY_TYPE_1_HEALTH = 1
ENEMY_TYPE_2_HEALTH = 2
ENEMY_TYPE_3_HEALTH = 3

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type):
        super().__init__()
        self.enemy_type = enemy_type
        if self.enemy_type == 1:
            self.image = pygame.image.load('assets/images/enemyimg1.png').convert_alpha()
            self.speed = ENEMY_TYPE_1_SPEED
            self.health = ENEMY_TYPE_1_HEALTH
        elif self.enemy_type == 2:
            self.image = pygame.image.load('assets/images/enemyimg2.png').convert_alpha()
            self.speed = ENEMY_TYPE_2_SPEED
            self.health = ENEMY_TYPE_2_HEALTH
        elif self.enemy_type == 3:
            self.image = pygame.image.load('assets/images/enemyimg3.png').convert_alpha()
            self.speed = ENEMY_TYPE_3_SPEED
            self.health = ENEMY_TYPE_3_HEALTH
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def update(self):
        self.rect.y += self.speed
        # Remove enemy if it goes off screen
        if self.rect.top > pygame.display.get_surface().get_height():
            self.kill()


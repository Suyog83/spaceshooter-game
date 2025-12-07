import pygame
import random
import math
from bullet import Bullet

# Constants
BOSS_SPEED = 3
BOSS_HEALTH = 300
BOSS_BULLET_SPEED = 7
BOSS_SHOOT_INTERVAL = 800
BOSS_PATTERN_CHANGE_TIME = 5000
BOSS_MIN_Y = 150
BOSS_MAX_Y = 300

class BossType:
    NORMAL = "normal"
    LASER = "laser"
    BERSERKER = "berserker"

class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y, boss_type=BossType.NORMAL):
        super().__init__()
        self.boss_type = boss_type
        self.image = pygame.image.load('assets/images/boss.png').convert_alpha()
        
        if boss_type == BossType.LASER:
            self.image = pygame.transform.scale(self.image, (120, 120))
            self.health = BOSS_HEALTH * 1.2
            self.shoot_interval = BOSS_SHOOT_INTERVAL * 1.5
        elif boss_type == BossType.BERSERKER:
            self.image = pygame.transform.scale(self.image, (100, 100))
            self.health = BOSS_HEALTH * 0.8
            self.shoot_interval = BOSS_SHOOT_INTERVAL * 0.6
        else:
            self.image = pygame.transform.scale(self.image, (150, 150))
            self.health = BOSS_HEALTH
            self.shoot_interval = BOSS_SHOOT_INTERVAL
            
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.direction = 1
        self.last_shot_time = pygame.time.get_ticks()
        self.last_pattern_change = pygame.time.get_ticks()
        self.bullets = pygame.sprite.Group()
        self.pattern = 0
        self.initial_y = BOSS_MIN_Y
        self.oscillation = 0
        self.oscillation_speed = 0.05
        self.oscillation_range = 50
        
        # Special attributes for different boss types
        if boss_type == BossType.BERSERKER:
            self.oscillation_speed = 0.1
            self.oscillation_range = 80
        
    def update(self):
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_pattern_change > BOSS_PATTERN_CHANGE_TIME:
            if self.boss_type == BossType.NORMAL:
                self.pattern = (self.pattern + 1) % 3
            elif self.boss_type == BossType.LASER:
                self.pattern = (self.pattern + 1) % 2  # Only two patterns for laser boss
            elif self.boss_type == BossType.BERSERKER:
                self.pattern = random.randint(0, 3)  # Random pattern for berserker
            self.last_pattern_change = current_time

        self.oscillation += self.oscillation_speed
        self.rect.y = self.initial_y + math.sin(self.oscillation) * self.oscillation_range
        
        speed_multiplier = 2 if self.boss_type == BossType.BERSERKER else 1
        self.rect.x += BOSS_SPEED * self.direction * speed_multiplier
        if self.rect.right >= pygame.display.get_surface().get_width() or self.rect.left <= 0:
            self.direction *= -1

        if current_time - self.last_shot_time > self.shoot_interval:
            self.shoot()
            self.last_shot_time = current_time

        self.bullets.update()
        for bullet in self.bullets:
            if bullet.rect.bottom < 0 or bullet.rect.top > pygame.display.get_surface().get_height():
                bullet.kill()

    def shoot(self):
        if self.boss_type == BossType.LASER:
            self._laser_shoot()
        elif self.boss_type == BossType.BERSERKER:
            self._berserker_shoot()
        else:
            self._normal_shoot()

    def _normal_shoot(self):
        if self.pattern == 0:  # Straight down
            bullet = Bullet(self.rect.centerx, self.rect.bottom)
            bullet.speedy = BOSS_BULLET_SPEED
            self.bullets.add(bullet)
        
        elif self.pattern == 1:  # Spread shot
            for angle in range(-30, 31, 15):
                bullet = Bullet(self.rect.centerx, self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * math.cos(math.radians(angle))
                bullet.speedx = BOSS_BULLET_SPEED * math.sin(math.radians(angle))
                self.bullets.add(bullet)
        
        else:  # Circular pattern
            for angle in range(0, 360, 45):
                bullet = Bullet(self.rect.centerx, self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * math.cos(math.radians(angle))
                bullet.speedx = BOSS_BULLET_SPEED * math.sin(math.radians(angle))
                self.bullets.add(bullet)

    def _laser_shoot(self):
        if self.pattern == 0:  # Twin laser beams
            for offset in [-30, 30]:
                bullet = Bullet(self.rect.centerx, self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * 1.5
                bullet.speedx = BOSS_BULLET_SPEED * math.sin(math.radians(offset))
                self.bullets.add(bullet)
        else:  # Sweeping laser
            for angle in range(-60, 61, 20):
                bullet = Bullet(self.rect.centerx, self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * math.cos(math.radians(angle))
                bullet.speedx = BOSS_BULLET_SPEED * math.sin(math.radians(angle))
                self.bullets.add(bullet)

    def _berserker_shoot(self):
        if self.pattern == 0:  # Rapid fire
            for _ in range(3):
                bullet = Bullet(self.rect.centerx + random.randint(-20, 20), self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * 1.2
                bullet.speedx = random.uniform(-2, 2)
                self.bullets.add(bullet)
        elif self.pattern == 1:  # Spiral pattern
            for angle in range(0, 360, 30):
                bullet = Bullet(self.rect.centerx, self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * math.cos(math.radians(angle + self.oscillation * 50))
                bullet.speedx = BOSS_BULLET_SPEED * math.sin(math.radians(angle + self.oscillation * 50))
                self.bullets.add(bullet)
        else:  # Chaos pattern
            for _ in range(5):
                angle = random.uniform(0, 360)
                bullet = Bullet(self.rect.centerx, self.rect.bottom)
                bullet.speedy = BOSS_BULLET_SPEED * math.cos(math.radians(angle))
                bullet.speedx = BOSS_BULLET_SPEED * math.sin(math.radians(angle))
                self.bullets.add(bullet)

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.kill()

    def alive(self):
        """Check if boss is still alive."""
        return self.health > 0


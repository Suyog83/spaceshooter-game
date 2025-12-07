import pygame
from bullet import Bullet

# Constants
BASE_PLAYER_SPEED = 5
BASE_PLAYER_WIDTH = 70
BASE_PLAYER_HEIGHT = 70
POWER_UP_DURATION = 5000  # Power-up duration in milliseconds
SHOOT_DELAY = 50  # Delay between shots in milliseconds

class ShipType:
    BALANCED = "balanced"
    SPEED = "speed"
    TANK = "tank"
    GUNSHIP = "gunship"

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, ship_type=ShipType.BALANCED):
        super().__init__()
        self.ship_type = ship_type
        
        # Load and scale ship image
        self.image = pygame.image.load('assets/images/Spaceship.png').convert_alpha()
        
        # Set ship-specific attributes
        if ship_type == ShipType.SPEED:
            self.speed = BASE_PLAYER_SPEED * 1.5
            self.max_health = 80
            self.shoot_delay = SHOOT_DELAY * 1.2
            self.damage_multiplier = 0.9
            self.width = int(BASE_PLAYER_WIDTH * 0.8)
            self.height = int(BASE_PLAYER_HEIGHT * 0.8)
        elif ship_type == ShipType.TANK:
            self.speed = BASE_PLAYER_SPEED * 0.7
            self.max_health = 150
            self.shoot_delay = SHOOT_DELAY * 1.3
            self.damage_multiplier = 1.2
            self.width = int(BASE_PLAYER_WIDTH * 1.2)
            self.height = int(BASE_PLAYER_HEIGHT * 1.2)
        elif ship_type == ShipType.GUNSHIP:
            self.speed = BASE_PLAYER_SPEED * 0.8
            self.max_health = 90
            self.shoot_delay = SHOOT_DELAY * 0.6
            self.damage_multiplier = 1.1
            self.width = BASE_PLAYER_WIDTH
            self.height = BASE_PLAYER_HEIGHT
        else:  # Balanced ship
            self.speed = BASE_PLAYER_SPEED
            self.max_health = 100
            self.shoot_delay = SHOOT_DELAY
            self.damage_multiplier = 1.0
            self.width = BASE_PLAYER_WIDTH
            self.height = BASE_PLAYER_HEIGHT
            
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Initialize attributes
        self.health = self.max_health
        self.bullets = pygame.sprite.Group()
        self.last_shot_time = pygame.time.get_ticks()
        
        # Power-up attributes
        self.shot_type = "single"
        self.shot_end_time = 0
        self.speed_multiplier = 1.0
        self.speed_boost_end_time = 0
        self.shield = 0
        self.shield_end_time = 0
        self.fire_rate_multiplier = 1.0
        self.rapid_fire_end_time = 0

    def update(self, keys):
        # Update power-up states
        current_time = pygame.time.get_ticks()
        if current_time > self.shot_end_time:
            self.shot_type = "single"
        if current_time > self.speed_boost_end_time:
            self.speed_multiplier = 1.0
        if current_time > self.shield_end_time:
            self.shield = 0
        if current_time > self.rapid_fire_end_time:
            self.fire_rate_multiplier = 1.0

        # Calculate current speed with power-ups
        current_speed = self.speed * self.speed_multiplier
        
        # Movement
        if keys[pygame.K_LEFT]:
            self.rect.x -= current_speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += current_speed
        if keys[pygame.K_UP]:
            self.rect.y -= current_speed
        if keys[pygame.K_DOWN]:
            self.rect.y += current_speed
        if keys[pygame.K_SPACE]:
            self.shoot()

        # Keep player on screen
        self.rect.x = max(0, min(self.rect.x, pygame.display.get_surface().get_width() - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, pygame.display.get_surface().get_height() - self.rect.height))

    def shoot(self):
        current_time = pygame.time.get_ticks()
        current_shoot_delay = self.shoot_delay / self.fire_rate_multiplier
        
        if current_time - self.last_shot_time > current_shoot_delay:
            if self.shot_type == "single":
                bullet = Bullet(self.rect.centerx, self.rect.top)
                bullet.damage *= self.damage_multiplier
                self.bullets.add(bullet)
            elif self.shot_type == "triple":
                # Center bullet
                bullet_center = Bullet(self.rect.centerx, self.rect.top)
                bullet_center.damage *= self.damage_multiplier
                # Side bullets
                bullet_left = Bullet(self.rect.centerx - 20, self.rect.top)
                bullet_right = Bullet(self.rect.centerx + 20, self.rect.top)
                bullet_left.damage *= self.damage_multiplier
                bullet_right.damage *= self.damage_multiplier
                bullet_left.speedx = -2
                bullet_right.speedx = 2
                self.bullets.add(bullet_center, bullet_left, bullet_right)
            
            self.last_shot_time = current_time

    def take_damage(self, amount):
        if self.shield > 0:
            self.shield -= amount
            if self.shield < 0:
                remaining_damage = -self.shield
                self.shield = 0
                self.health -= remaining_damage
        else:
            self.health -= amount

    def power_up(self):
        self.shot_type = "triple"
        self.shot_end_time = pygame.time.get_ticks() + POWER_UP_DURATION
        self.speed_boost_end_time = pygame.time.get_ticks() + POWER_UP_DURATION
        self.shield = 100
        self.shield_end_time = pygame.time.get_ticks() + POWER_UP_DURATION
        self.fire_rate_multiplier = 0.5
        self.rapid_fire_end_time = pygame.time.get_ticks() + POWER_UP_DURATION
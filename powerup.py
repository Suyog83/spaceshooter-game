import pygame
import random

# Constants
POWER_UP_SPEED = 2

class PowerUpType:
    TRIPLE_SHOT = "triple_shot"
    SPEED_BOOST = "speed_boost"
    SHIELD = "shield"
    HEALTH = "health"
    RAPID_FIRE = "rapid_fire"

    @classmethod
    def get_all_types(cls):
        return [cls.TRIPLE_SHOT, cls.SPEED_BOOST, cls.SHIELD, cls.HEALTH, cls.RAPID_FIRE]

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, x, y, power_type=None):
        super().__init__()
        if power_type is None:
            power_type = random.choice(PowerUpType.get_all_types())
        self.power_type = power_type
        
        # Load and scale base image
        self.base_image = pygame.image.load('assets/images/power.png').convert_alpha()
        self.base_image = pygame.transform.scale(self.base_image, (50, 50))
        
        # Create colored overlay based on power-up type
        self.image = self.base_image.copy()
        if power_type == PowerUpType.TRIPLE_SHOT:
            self._colorize((255, 0, 0))  # Red for triple shot
        elif power_type == PowerUpType.SPEED_BOOST:
            self._colorize((0, 255, 0))  # Green for speed boost
        elif power_type == PowerUpType.SHIELD:
            self._colorize((0, 0, 255))  # Blue for shield
        elif power_type == PowerUpType.HEALTH:
            self._colorize((255, 192, 203))  # Pink for health
        elif power_type == PowerUpType.RAPID_FIRE:
            self._colorize((255, 165, 0))  # Orange for rapid fire
            
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Effect duration in milliseconds
        self.duration = {
            PowerUpType.TRIPLE_SHOT: 10000,  # 10 seconds
            PowerUpType.SPEED_BOOST: 8000,   # 8 seconds
            PowerUpType.SHIELD: 15000,       # 15 seconds
            PowerUpType.RAPID_FIRE: 12000,   # 12 seconds
            PowerUpType.HEALTH: 0            # Instant effect
        }[power_type]
        
        # Effect strength
        self.strength = {
            PowerUpType.TRIPLE_SHOT: 3,      # Number of shots
            PowerUpType.SPEED_BOOST: 1.5,    # Speed multiplier
            PowerUpType.SHIELD: 100,         # Shield health
            PowerUpType.RAPID_FIRE: 2.5,     # Fire rate multiplier
            PowerUpType.HEALTH: 50           # Health points to restore
        }[power_type]

    def _colorize(self, color):
        """Apply a color tint to the power-up image."""
        colored = self.image.copy()
        colored.fill(color, special_flags=pygame.BLEND_RGBA_MULT)
        self.image = colored

    def update(self):
        self.rect.y += POWER_UP_SPEED
        # Remove power-up if it goes off screen
        if self.rect.top > pygame.display.get_surface().get_height():
            self.kill()

    def apply_effect(self, player):
        """Apply the power-up effect to the player."""
        if self.power_type == PowerUpType.TRIPLE_SHOT:
            player.shot_type = "triple"
            player.shot_end_time = pygame.time.get_ticks() + self.duration
        elif self.power_type == PowerUpType.SPEED_BOOST:
            player.speed_multiplier = self.strength
            player.speed_boost_end_time = pygame.time.get_ticks() + self.duration
        elif self.power_type == PowerUpType.SHIELD:
            player.shield = self.strength
            player.shield_end_time = pygame.time.get_ticks() + self.duration
        elif self.power_type == PowerUpType.HEALTH:
            player.health = min(player.max_health, player.health + self.strength)
        elif self.power_type == PowerUpType.RAPID_FIRE:
            player.fire_rate_multiplier = self.strength
            player.rapid_fire_end_time = pygame.time.get_ticks() + self.duration

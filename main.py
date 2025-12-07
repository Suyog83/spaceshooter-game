import pygame
import os
import random
import math
from player import Player, ShipType
from bullet import Bullet
from enemy import Enemy
from powerup import PowerUp, PowerUpType
from boss import Boss

# Initialize Pygame
pygame.init()
pygame.mixer.init()  # Initialize sound mixer

# Constants
SCREEN_WIDTH = 1350
SCREEN_HEIGHT = 770
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Screen setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()

# Animated space background with stars and parallax scrolling
class AnimatedBackground:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.stars_layers = []
        self.generate_star_layers()
        self.frame = 0
        self.scroll_speed = 3  # Speed of forward movement
        
    def generate_star_layers(self):
        """Generate multiple layers of stars for parallax effect"""
        # Create 3 layers of stars at different distances
        for layer in range(3):
            layer_stars = []
            num_stars = 80 + (layer * 40)  # More stars in distant layers
            speed_factor = 0.5 + (layer * 0.25)  # Different speeds
            
            for _ in range(num_stars):
                x = random.randint(0, self.width)
                y = random.randint(0, self.height)
                brightness = random.randint(50, 200) if layer == 0 else random.randint(30, 100)
                size = max(1, 3 - layer)  # Smaller stars in distance
                twinkle_speed = random.randint(3, 10)
                
                layer_stars.append({
                    'x': x,
                    'y': y,
                    'brightness': brightness,
                    'size': size,
                    'twinkle_speed': twinkle_speed,
                    'max_brightness': brightness,
                    'speed_factor': speed_factor,
                    'original_y': y
                })
            
            self.stars_layers.append(layer_stars)
    
    def update(self):
        """Update star animation and parallax scrolling"""
        self.frame += 1
        
        for layer_idx, layer in enumerate(self.stars_layers):
            for star in layer:
                # Twinkling effect
                star['brightness'] = int(
                    star['max_brightness'] * (0.5 + 0.5 * math.sin(self.frame / star['twinkle_speed']))
                )
                star['brightness'] = max(20, min(255, star['brightness']))
                
                # Parallax scrolling - move stars downward to simulate forward movement
                scroll_amount = (self.frame * self.scroll_speed * star['speed_factor']) % self.height
                star['y'] = (star['original_y'] + scroll_amount) % self.height
    
    def draw(self, surface):
        """Draw the animated space background with parallax effect"""
        # Draw deep space gradient background
        surface.fill((2, 2, 15))
        
        # Draw star layers from back to front
        for layer in self.stars_layers:
            for star in layer:
                color = (
                    int(star['brightness']), 
                    int(star['brightness']), 
                    int(star['brightness'] * 0.8)
                )
                pygame.draw.circle(surface, color, (int(star['x']), int(star['y'])), star['size'])

# Create animated background
animated_bg = AnimatedBackground(SCREEN_WIDTH, SCREEN_HEIGHT)

# High score file
HIGH_SCORE_FILE = "high_score.txt"

# Sound effects
try:
    shoot_sound = pygame.mixer.Sound('assets/sounds/shoot.wav')
    explosion_sound = pygame.mixer.Sound('assets/sounds/explosion.wav')
    powerup_sound = pygame.mixer.Sound('assets/sounds/powerup.wav')
    game_over_sound = pygame.mixer.Sound('assets/sounds/gameover.wav')
except pygame.error:
    print("Warning: Some sound files could not be loaded")
    shoot_sound = explosion_sound = powerup_sound = game_over_sound = None

def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as file:
            return int(file.read())
    return 0

def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as file:
        file.write(str(score))

def draw_ship_selection():
    """Draw the ship selection screen and return the selected ship type."""
    selection_bg = AnimatedBackground(SCREEN_WIDTH, SCREEN_HEIGHT)
    font = pygame.font.Font(None, 48)
    title = font.render("Select Your Ship", True, WHITE)

    ships = [
        (ShipType.BALANCED, "Balanced Ship", "All-round performance"),
        (ShipType.SPEED, "Speed Ship", "Fast but fragile"),
        (ShipType.TANK, "Tank Ship", "Slow but tough"),
        (ShipType.GUNSHIP, "Gunship", "Rapid fire specialist")
    ]

    selected = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(ships)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(ships)
                elif event.key == pygame.K_RETURN:
                    return ships[selected][0]

        # Draw animated background
        selection_bg.draw(screen)
        selection_bg.update()
        
        # Draw ship selection UI
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 50))
        for i, (ship_type, name, desc) in enumerate(ships):
            color = GREEN if i == selected else WHITE
            y_pos = 200 + i * 80
            
            # Draw ship name
            text = font.render(name, True, color)
            screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, y_pos))
            
            # Draw ship description
            desc_font = pygame.font.Font(None, 24)
            desc_text = desc_font.render(desc, True, color)
            screen.blit(desc_text, (SCREEN_WIDTH // 2 - desc_text.get_width() // 2, y_pos + 30))

        instructions = font.render("Use UP/DOWN arrows and ENTER to select", True, WHITE)
        screen.blit(instructions, (SCREEN_WIDTH // 2 - instructions.get_width() // 2, SCREEN_HEIGHT - 100))
        
        pygame.display.flip()
        clock.tick(FPS)

def main():
    # Ship selection
    ship_type = draw_ship_selection()
    if ship_type is None:
        return

    # Player setup
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50, ship_type)

    # Game objects setup
    enemies = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    bosses = pygame.sprite.Group()

    # Score setup
    score = 0
    high_score = load_high_score()
    font = pygame.font.Font(None, 36)

    # Spawn timers
    spawn_timer = 0
    powerup_spawn_timer = 0
    last_boss_spawn_score = 0

    # Game loop
    running = True
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Get pressed keys
        keys = pygame.key.get_pressed()

        # Update game objects
        player.update(keys)
        player.bullets.update()
        enemies.update()
        powerups.update()
        bosses.update()
        animated_bg.update()

        # Spawn enemies and power-ups
        spawn_timer += 1
        powerup_spawn_timer += 1

        if spawn_timer >= 30:  # Spawn enemy every 30 frames
            x = random.randint(0, SCREEN_WIDTH - 50)
            y = -50
            enemy_type = random.randint(1, 3)
            enemy = Enemy(x, y, enemy_type)
            enemies.add(enemy)
            spawn_timer = 0

        if powerup_spawn_timer >= 300:  # Spawn power-up every 300 frames
            x = random.randint(0, SCREEN_WIDTH - 30)
            y = -30
            powerup = PowerUp(x, y)
            powerups.add(powerup)
            powerup_spawn_timer = 0

        # Spawn boss at certain score
        if score >= 100 and score - last_boss_spawn_score >= 100 and len(bosses) == 0:
            boss = Boss(SCREEN_WIDTH // 2, 150)
            bosses.add(boss)
            last_boss_spawn_score = score

        # Check for collisions
        for bullet in player.bullets:
            # Enemy collisions
            hit_enemies = pygame.sprite.spritecollide(bullet, enemies, True)
            if hit_enemies:
                bullet.kill()
                score += len(hit_enemies)
                if explosion_sound:
                    explosion_sound.play()

            # Boss collisions
            hit_bosses = pygame.sprite.spritecollide(bullet, bosses, False)
            for boss in hit_bosses:
                boss.take_damage(bullet.damage)
                bullet.kill()
                if not boss.alive():
                    score += 20
                    if explosion_sound:
                        explosion_sound.play()

        # Player collision with enemies or boss
        if pygame.sprite.spritecollide(player, enemies, False) or pygame.sprite.spritecollide(player, bosses, False):
            if game_over_sound:
                game_over_sound.play()
            running = False

        # Power-up collisions
        for powerup in pygame.sprite.spritecollide(player, powerups, True):
            powerup.apply_effect(player)
            if powerup_sound:
                powerup_sound.play()

        # Boss bullet collisions
        for boss in bosses:
            if pygame.sprite.spritecollide(player, boss.bullets, True):
                player.take_damage(10)
                if player.health <= 0:
                    if game_over_sound:
                        game_over_sound.play()
                    running = False

        # Draw everything
        animated_bg.draw(screen)
        screen.blit(player.image, player.rect)
        player.bullets.draw(screen)
        enemies.draw(screen)
        powerups.draw(screen)
        bosses.draw(screen)
        for boss in bosses:
            boss.bullets.draw(screen)

        # Draw HUD
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        high_score_text = font.render(f"High Score: {high_score}", True, WHITE)
        screen.blit(high_score_text, (10, 40))
        health_text = font.render(f"Health: {player.health}", True, WHITE)
        screen.blit(health_text, (10, 70))
        if player.shield > 0:
            shield_text = font.render(f"Shield: {player.shield}", True, BLUE)
            screen.blit(shield_text, (10, 100))

        pygame.display.flip()
        clock.tick(FPS)

    # Update high score
    if score > high_score:
        high_score = score
        save_high_score(high_score)

    # Game over screen
    while True:
        screen.fill(BLACK)
        
        # Draw final scores
        final_score_text = font.render(f"Final Score: {score}", True, WHITE)
        screen.blit(final_score_text, (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        high_score_text = font.render(f"High Score: {high_score}", True, WHITE)
        screen.blit(high_score_text, (SCREEN_WIDTH // 2 - high_score_text.get_width() // 2, SCREEN_HEIGHT // 2))
        
        # Draw options
        play_again_text = font.render("Press P to Play Again or Q to Quit", True, WHITE)
        screen.blit(play_again_text, (SCREEN_WIDTH // 2 - play_again_text.get_width() // 2, SCREEN_HEIGHT // 2 + 50))
        
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    main()
                    return
                if event.key == pygame.K_q:
                    pygame.quit()
                    return

if __name__ == "__main__":
    main()
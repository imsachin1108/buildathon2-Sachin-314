"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""
import random

import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Catcher")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B)
BG = (18, 20, 36)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
METEOR_COLOR = (235, 75, 75)
HEART_COLOR = (255, 110, 140)

PLAYER_SPEED = 7
STAR_SIZE = 26
METEOR_SIZE = 38


def make_star():
    return {
        "rect": pygame.Rect(
            random.randint(0, WIDTH - STAR_SIZE),
            random.randint(-120, -STAR_SIZE),
            STAR_SIZE,
            STAR_SIZE,
        ),
        "speed": random.randint(3, 6),
    }


def make_meteor(difficulty=0):
    min_speed = min(9, 4 + difficulty // 2)
    max_speed = min(13, 7 + difficulty // 2)
    return {
        "rect": pygame.Rect(
            random.randint(0, WIDTH - METEOR_SIZE),
            random.randint(-180, -METEOR_SIZE),
            METEOR_SIZE,
            METEOR_SIZE,
        ),
        "speed": random.randint(min_speed, max_speed),
    }


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, lives, stars, meteors, high_score
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0
    lives = 3
    stars = [make_star() for _ in range(4)]
    meteors = [make_meteor() for _ in range(4)]
    if "high_score" not in globals():
        high_score = 0


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"
        # TEMPORARY: press Q to test the game-over screen.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_q and state == "playing":
            state = "game_over"

    # ===== 2. UPDATE =====
    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())

        difficulty = score // 50
        target_meteors = min(9, 4 + difficulty)
        while len(meteors) < target_meteors:
            meteors.append(make_meteor(difficulty))

        # Move stars & check collection
        for star in stars:
            star["rect"].y += star["speed"]
            if player.colliderect(star["rect"]):
                score += 10
                if score > high_score:
                    high_score = score
                star["rect"] = make_star()["rect"]
            elif star["rect"].top > HEIGHT:
                star["rect"] = make_star()["rect"]

        # Move meteors & check collisions
        for meteor in meteors:
            meteor["rect"].y += meteor["speed"]
            if player.colliderect(meteor["rect"]):
                lives -= 1
                meteor["rect"] = make_meteor(difficulty)["rect"]
                if lives <= 0:
                    state = "game_over"
                    break
            elif meteor["rect"].top > HEIGHT:
                meteor["rect"] = make_meteor(difficulty)["rect"]

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("STAR CATCHER", big_font, GOLD, 210)
        draw_text("Arrow keys to move", font, WHITE, 300)
        draw_text("Catch gold stars (+10), dodge red meteors", font, WHITE, 340)
        draw_text("Press SPACE to start", font, WHITE, 400)

    elif state == "playing":
        for star in stars:
            pygame.draw.rect(screen, GOLD, star["rect"], border_radius=6)

        for meteor in meteors:
            pygame.draw.rect(screen, METEOR_COLOR, meteor["rect"], border_radius=8)

        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)

        screen.blit(font.render(f"Score: {score}", True, WHITE), (12, 10))
        screen.blit(font.render(f"Best: {high_score}", True, GOLD), (12, 44))
        lives_surf = font.render(f"Lives: {lives}", True, HEART_COLOR)
        screen.blit(lives_surf, (WIDTH - lives_surf.get_width() - 12, 10))

    else:  # game_over
        draw_text("GAME OVER", big_font, (255, 90, 90), 205)
        draw_text(f"Score: {score}", font, WHITE, 295)
        draw_text(f"Best: {high_score}", font, GOLD, 335)
        draw_text("Press SPACE to play again", font, WHITE, 395)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
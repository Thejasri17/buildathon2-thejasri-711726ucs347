
import random
import pygame

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours
BG = (45, 45, 45)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)

PLAYER_SPEED = 7
ENEMY_SPEED = 5


def reset_game():
    global player, enemies, score, enemy_speed, road_lines

    player = pygame.Rect(375, 480, 50, 80)

    enemies = []

    score = 0
    enemy_speed = 5

    road_lines = [pygame.Rect(395, y, 10, 50)
                  for y in range(0, HEIGHT, 100)]


def draw_text(text, the_font, color, center_y):
    surface = the_font.render(text, True, color)
    screen.blit(
        surface,
        surface.get_rect(center=(WIDTH // 2, center_y))
    )


reset_game()
state = "start"
running = True

# ---------- Game Loop ----------
while running:

    # 1. EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if state in ("start", "game_over"):
                    reset_game()
                    state = "playing"

    # 2. UPDATE
    if state == "playing":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        player.clamp_ip(screen.get_rect())

        # Move road lines
        for line in road_lines:
            line.y += enemy_speed

            if line.y > HEIGHT:
                line.y = -50

        # Create enemy cars
        if random.randint(1, 35) == 1:
            enemy_x = random.choice([270, 370, 470])
            enemy = pygame.Rect(enemy_x, -80, 50, 80)
            enemies.append(enemy)

        # Move enemy cars
        for enemy in enemies[:]:
            enemy.y += enemy_speed

            if enemy.y > HEIGHT:
                enemies.remove(enemy)
                score += 1

        # Increase speed
        enemy_speed = 5 + score // 5

        # Check collision
        for enemy in enemies:
            if player.colliderect(enemy):
                state = "game_over"

    # 3. DRAW
    screen.fill(BG)

    if state == "start":

        draw_text("CAR RACING GAME", big_font, YELLOW, 220)
        draw_text("Use LEFT and RIGHT arrows", font, WHITE, 310)
        draw_text("Avoid the enemy cars!", font, WHITE, 360)
        draw_text("Press SPACE to start", font, WHITE, 420)

    elif state == "playing":

        # Road
        pygame.draw.rect(screen, (60, 60, 60),
                         (220, 0, 360, HEIGHT))

        # Road borders
        pygame.draw.line(screen, WHITE, (220, 0),
                         (220, HEIGHT), 5)

        pygame.draw.line(screen, WHITE, (580, 0),
                         (580, HEIGHT), 5)

        # Road middle lines
        for line in road_lines:
            pygame.draw.rect(screen, WHITE, line)

        # Player car
        pygame.draw.rect(screen, BLUE, player,
                         border_radius=10)

        # Player windows
        pygame.draw.rect(screen, WHITE,
                         (player.x + 10, player.y + 10, 30, 20))

        # Enemy cars
        for enemy in enemies:
            pygame.draw.rect(screen, RED, enemy,
                             border_radius=10)

            pygame.draw.rect(screen, YELLOW,
                             (enemy.x + 10, enemy.y + 10, 30, 20))

        # Score
        screen.blit(
            font.render(f"Score: {score}", True, WHITE),
            (10, 10)
        )

    else:

        draw_text("GAME OVER", big_font, RED, 220)
        draw_text(f"Your Score: {score}", font, WHITE, 310)
        draw_text("Press SPACE to restart", font, WHITE, 380)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

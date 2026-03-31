import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 600, 600
TILE = 30
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man")

# Colors
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

clock = pygame.time.Clock()

# Maze layout (1 = wall, 0 = path)
maze = [
    "11111111111111111111",
    "10000000001100000001",
    "10111111101101111101",
    "10100000100001000001",
    "10101110111101110101",
    "10001000000000001001",
    "11101111101111101111",
    "10000000000000000001",
    "10111101111101111101",
    "10000001000001000001",
    "11111101101101111111",
    "10000000001100000001",
    "10111111101111111101",
    "10000000000000000001",
    "11111111111111111111",
]

# Convert to walls
walls = []
dots = []

for y, row in enumerate(maze):
    for x, col in enumerate(row):
        if col == "1":
            walls.append(pygame.Rect(x*TILE, y*TILE, TILE, TILE))
        else:
            dots.append(pygame.Rect(x*TILE+10, y*TILE+10, 8, 8))

# Player
player = pygame.Rect(30, 30, TILE-6, TILE-6)
player_speed = 3

# Ghost
ghost = pygame.Rect(300, 300, TILE-6, TILE-6)
ghost_dir = random.choice([(1,0),(-1,0),(0,1),(0,-1)])
ghost_speed = 2

score = 0
font = pygame.font.SysFont(None, 30)

def move(rect, dx, dy):
    new_rect = rect.move(dx, dy)
    for wall in walls:
        if new_rect.colliderect(wall):
            return rect
    return new_rect

# Game loop
while True:
    screen.fill(BLACK)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Player movement
    keys = pygame.key.get_pressed()
    dx = dy = 0
    if keys[pygame.K_LEFT]:
        dx = -player_speed
    if keys[pygame.K_RIGHT]:
        dx = player_speed
    if keys[pygame.K_UP]:
        dy = -player_speed
    if keys[pygame.K_DOWN]:
        dy = player_speed

    player = move(player, dx, dy)

    # Ghost movement
    gx, gy = ghost_dir
    new_ghost = move(ghost, gx*ghost_speed, gy*ghost_speed)
    if new_ghost == ghost:
        ghost_dir = random.choice([(1,0),(-1,0),(0,1),(0,-1)])
    else:
        ghost = new_ghost

    # Eat dots
    for dot in dots[:]:
        if player.colliderect(dot):
            dots.remove(dot)
            score += 1

    # Collision with ghost
    if player.colliderect(ghost):
        print("Game Over!")
        pygame.quit()
        sys.exit()

    # Win condition
    if not dots:
        print("You Win!")
        pygame.quit()
        sys.exit()

    # Draw walls
    for wall in walls:
        pygame.draw.rect(screen, BLUE, wall)

    # Draw dots
    for dot in dots:
        pygame.draw.rect(screen, WHITE, dot)

    # Draw player
    pygame.draw.circle(screen, YELLOW, player.center, TILE//2 - 3)

    # Draw ghost
    pygame.draw.rect(screen, RED, ghost)

    # Score
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)
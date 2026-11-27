import random
import sys

import pygame

# ---------- Step 2: settings ----------
CELL = 20
COLS, ROWS = 30, 24
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL

BG = (255, 228, 240)          # soft blush background
GRID = (255, 214, 232)        # faint grid lines
SNAKE_HEAD = (255, 20, 147)   # deep pink
SNAKE_BODY = (255, 105, 180)  # hot pink
FOOD = (199, 21, 133)         # magenta berry
TEXT = (136, 14, 79)          # dark rose

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pink Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28, bold=True)
big_font = pygame.font.SysFont("arial", 48, bold=True)


# ---------- Step 3: helpers ----------
def random_food(snake):
    while True:
        pos = (random.randrange(COLS), random.randrange(ROWS))
        if pos not in snake:
            return pos


def draw_cell(pos, color, radius=6):
    rect = pygame.Rect(pos[0] * CELL + 1, pos[1] * CELL + 1, CELL - 2, CELL - 2)
    pygame.draw.rect(screen, color, rect, border_radius=radius)


def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, GRID, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, GRID, (0, y), (WIDTH, y))


def draw_center(text, f, y):
    surf = f.render(text, True, TEXT)
    screen.blit(surf, surf.get_rect(center=(WIDTH // 2, y)))


# ---------- Step 4: game loop ----------
def play():
    snake = [(COLS // 2, ROWS // 2), (COLS // 2 - 1, ROWS // 2), (COLS // 2 - 2, ROWS // 2)]
    direction = (1, 0)
    next_dir = direction
    food = random_food(snake)
    score = 0
    speed = 8

    while True:
        # --- input ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                    next_dir = (0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                    next_dir = (0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                    next_dir = (-1, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                    next_dir = (1, 0)

        # --- update ---
        direction = next_dir
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        hit_wall = not (0 <= head[0] < COLS and 0 <= head[1] < ROWS)
        if hit_wall or head in snake:
            return score  # game over

        snake.insert(0, head)
        if head == food:
            score += 1
            speed = min(20, 8 + score // 3)  # speeds up as you grow
            food = random_food(snake)
        else:
            snake.pop()

        # --- draw ---
        screen.fill(BG)
        draw_grid()
        draw_cell(food, FOOD, radius=10)
        for segment in snake[1:]:
            draw_cell(segment, SNAKE_BODY)
        draw_cell(snake[0], SNAKE_HEAD)
        screen.blit(font.render(f"Score: {score}", True, TEXT), (10, 8))

        pygame.display.flip()
        clock.tick(speed)


# ---------- Step 5: game over screen ----------
def game_over(score):
    screen.fill(BG)
    draw_center("Game Over", big_font, HEIGHT // 2 - 50)
    draw_center(f"Score: {score}", font, HEIGHT // 2 + 5)
    draw_center("Press SPACE to play again or ESC to quit", font, HEIGHT // 2 + 60)
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


while True:
    final_score = play()
    game_over(final_score)
import pygame
import sys
import random
from collections import deque

# --- Config ---
ROWS, COLS = 3, 3
CELL = 120
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL + 80
FPS = 60

# Colors
BACKGROUND = (250, 250, 250)
TILE_COLOR = (180, 180, 250)
EMPTY_COLOR = (230, 230, 230)
HIGHLIGHT = (220, 100, 100)
TEXT_COLOR = (0, 0, 0)

# Goal State
GOAL_STATE = ((1,2,3),(4,5,6),(7,8,0))

# Moves
MOVES = [(-1,0),(1,0),(0,-1),(0,1)]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Unique 3D 8-Puzzle")
font = pygame.font.SysFont("Arial", 48, bold=True)
small_font = pygame.font.SysFont("Arial", 28, bold=True)
clock = pygame.time.Clock()

# --- Helpers ---
def find_zero(state):
    for i in range(ROWS):
        for j in range(COLS):
            if state[i][j] == 0:
                return i, j

def swap(state, x1, y1, x2, y2):
    state = [list(row) for row in state]
    state[x1][y1], state[x2][y2] = state[x2][y2], state[x1][y1]
    return tuple(tuple(row) for row in state)

def get_neighbors(state):
    neighbors = []
    x, y = find_zero(state)
    for dx, dy in MOVES:
        nx, ny = x + dx, y + dy
        if 0 <= nx < ROWS and 0 <= ny < COLS:
            neighbors.append(swap(state, x, y, nx, ny))
    return neighbors

def is_solved(state):
    return state == GOAL_STATE

def draw_3d_tile(x, y, color):
    rect = pygame.Rect(x, y, CELL, CELL)
    pygame.draw.rect(screen, color, rect)
    # Glossy effect
    glossy = pygame.Rect(x, y, CELL, CELL//2)
    highlight = (min(color[0]+50,255), min(color[1]+50,255), min(color[2]+50,255))
    pygame.draw.rect(screen, highlight, glossy)
    # Shadow
    shadow = pygame.Rect(x, y+CELL//2, CELL, CELL//2)
    dark = (max(color[0]-40,0), max(color[1]-40,0), max(color[2]-40,0))
    pygame.draw.rect(screen, dark, shadow)
    # Border
    pygame.draw.rect(screen, (0,0,0), rect, 3)

def draw_puzzle(state):
    for i in range(ROWS):
        for j in range(COLS):
            x, y = j*CELL, i*CELL
            val = state[i][j]
            if val == 0:
                draw_3d_tile(x, y, EMPTY_COLOR)
            else:
                draw_3d_tile(x, y, TILE_COLOR)
                text = font.render(str(val), True, TEXT_COLOR)
                text_rect = text.get_rect(center=(x+CELL//2, y+CELL//2))
                screen.blit(text, text_rect)

def draw_moves(moves):
    panel = pygame.Rect(0, ROWS*CELL, WIDTH, 80)
    pygame.draw.rect(screen, (230,230,230), panel)
    text = small_font.render(f"Moves: {moves}", True, (0,0,0))
    screen.blit(text, (20, ROWS*CELL + 20))

def shuffle_puzzle(state, steps=30):
    """Randomly shuffle puzzle by making valid moves"""
    s = state
    for _ in range(steps):
        s = random.choice(get_neighbors(s))
    return s

# --- Game State ---
start_state = shuffle_puzzle(GOAL_STATE)
current_state = start_state
moves = 0

# --- Game Loop ---
running = True
while running:
    screen.fill(BACKGROUND)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            x0, y0 = find_zero(current_state)
            if event.key == pygame.K_UP:
                nx, ny = x0+1, y0
            elif event.key == pygame.K_DOWN:
                nx, ny = x0-1, y0
            elif event.key == pygame.K_LEFT:
                nx, ny = x0, y0+1
            elif event.key == pygame.K_RIGHT:
                nx, ny = x0, y0-1
            else:
                nx, ny = x0, y0

            if 0 <= nx < ROWS and 0 <= ny < COLS:
                current_state = swap(current_state, x0, y0, nx, ny)
                moves += 1

    draw_puzzle(current_state)
    draw_moves(moves)

    if is_solved(current_state):
        win_text = font.render("Puzzle Solved!", True, HIGHLIGHT)
        screen.blit(win_text, win_text.get_rect(center=(WIDTH//2, HEIGHT//2)))
    
    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()

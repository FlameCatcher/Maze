import pygame, random

# --- Settings ---
CELL_SIZE = 20
ROWS, COLS = 25, 25
WIDTH, HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
WHITE, BLACK, RED, GREEN = (255,255,255), (0,0,0), (255,0,0), (0,255,0)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# --- Maze generation (DFS) ---
maze = [[1]*COLS for _ in range(ROWS)]  # 1 = wall, 0 = path

def generate_maze(r, c):
    maze[r][c] = 0
    directions = [(0,2),(0,-2),(2,0),(-2,0)]
    random.shuffle(directions)
    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] == 1:
            maze[r+dr//2][c+dc//2] = 0
            generate_maze(nr, nc)

generate_maze(0, 0)

# --- Player ---
player_pos = [0, 0]

def draw_maze():
    for r in range(ROWS):
        for c in range(COLS):
            color = WHITE if maze[r][c] == 0 else BLACK
            pygame.draw.rect(screen, color, (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, GREEN, (COLS-1*CELL_SIZE, ROWS-1*CELL_SIZE, CELL_SIZE, CELL_SIZE)) # Exit
    pygame.draw.rect(screen, RED, (player_pos[1]*CELL_SIZE, player_pos[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

# --- Game loop ---
running = True
while running:
    screen.fill(BLACK)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    move = None
    if keys[pygame.K_UP]: move = (-1, 0)
    if keys[pygame.K_DOWN]: move = (1, 0)
    if keys[pygame.K_LEFT]: move = (0, -1)
    if keys[pygame.K_RIGHT]: move = (0, 1)

    if move:
        nr, nc = player_pos[0] + move[0], player_pos[1] + move[1]
        if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] == 0:
            player_pos = [nr, nc]

    if player_pos == [ROWS-1, COLS-1]:
        print("You Win!")
        running = False

    draw_maze()
    pygame.display.flip()
    clock.tick(10)

pygame.quit()

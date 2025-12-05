import pygame
import random
import sys

pygame.init()


ROWS = 15
COLS = 20
MINES = 40
TILE = 32

WIDTH = COLS * TILE
HEIGHT = ROWS * TILE
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Minesweeper")

FONT = pygame.font.SysFont("arial", 20)


GRAY = (180, 180, 180)
DARK = (100, 100, 100)
WHITE = (255, 255, 255)
RED = (255, 50, 50)
GREEN = (50, 200, 50)
BLUE = (50, 50, 255)


field = []
for r in range(ROWS):
    field.append([])
    for c in range(COLS):
        field[r].append({
            "mine": False,
            "open": False,
            "flag": False,
            "count": 0
        })


mines = 0
while mines < MINES:
    r = random.randint(0, ROWS - 1)
    c = random.randint(0, COLS - 1)
    if not field[r][c]["mine"]:
        field[r][c]["mine"] = True
        mines += 1


for r in range(ROWS):
    for c in range(COLS):
        if field[r][c]["mine"]:
            continue

        cnt = 0
        for rr in range(-1, 2):
            for cc in range(-1, 2):
                nr = r + rr
                nc = c + cc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if field[nr][nc]["mine"]:
                        cnt += 1
        field[r][c]["count"] = cnt



def open_tile(r, c):
    if field[r][c]["open"] or field[r][c]["flag"]:
        return
    field[r][c]["open"] = True

    if field[r][c]["count"] == 0:  # 주변 폭탄 없으면
        for rr in range(-1, 2):
            for cc in range(-1, 2):
                nr = r + rr
                nc = c + cc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if not (nr == r and nc == c):
                        open_tile(nr, nc)



def draw():
    for r in range(ROWS):
        for c in range(COLS):
            x = c * TILE
            y = r * TILE
            cell = field[r][c]

            if cell["open"]:
                pygame.draw.rect(SCREEN, WHITE, (x, y, TILE, TILE))
                pygame.draw.rect(SCREEN, DARK, (x, y, TILE, TILE), 1)

                if cell["mine"]:
                    pygame.draw.circle(SCREEN, RED, (x + 16, y + 16), 10)
                elif cell["count"] > 0:
                    txt = FONT.render(str(cell["count"]), True, BLUE)
                    SCREEN.blit(txt, (x + 10, y + 5))
            else:
                pygame.draw.rect(SCREEN, GRAY, (x, y, TILE, TILE))
                pygame.draw.rect(SCREEN, DARK, (x, y, TILE, TILE), 1)

                if cell["flag"]:
                    txt = FONT.render("🚩", True, RED)
                    SCREEN.blit(txt, (x + 4, y + 2))



def check_win():
    for r in range(ROWS):
        for c in range(COLS):
            if not field[r][c]["mine"] and not field[r][c]["open"]:
                return False
    return True



game_over = False
win = False

while True:
    SCREEN.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if not game_over:
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                r = my // TILE
                c = mx // TILE

                if event.button == 1:  # left click
                    if field[r][c]["mine"]:
                        game_over = True
                    else:
                        open_tile(r, c)

                    if check_win():
                        game_over = True
                        win = True

                elif event.button == 3:  # right click
                    field[r][c]["flag"] = not field[r][c]["flag"]

    draw()

    if game_over:
        msg = "🎉 CLEARED!" if win else "💥 GAME OVER!"
        text = FONT.render(msg, True, GREEN if win else RED)
        SCREEN.blit(text, (10, 10))

    pygame.display.flip()

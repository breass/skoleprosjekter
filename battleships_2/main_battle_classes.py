
from dataclasses import dataclass
import pygame as pg

#  Grid constants
ROW_COUNT = 10
COLUMN_COUNT = 10

WIDTH = 30
HEIGHT = 30
MARGIN = 2

SCREEN_WIDTH = (WIDTH + MARGIN) * COLUMN_COUNT + MARGIN
SCREEN_HEIGHT = (HEIGHT + MARGIN) * ROW_COUNT + MARGIN

#  Colors
BLACK = (255, 255, 255)
DARK_GREY = (65, 65, 65)
DARKEST_GREY = (100, 100, 100)
SEA_COLOR = (0, 157, 196)

window = pg.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])

SHIP_LENGTH_AMOUNT = {
                      1: 1, 
                      2: 1, 
                      3: 1, 
                      4: 1, 
                      5: 1
                           }


@dataclass
class Grid:
    grid = [[0 for _ in range(COLUMN_COUNT)] for _ in range(ROW_COUNT)]

    def create_gui_grid(self):
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):
                if self.grid[row][column] == 1:
                    color = DARKEST_GREY

                else:
                    color = SEA_COLOR

                x = (MARGIN + WIDTH) * column + MARGIN + WIDTH // 2
                y = (MARGIN + HEIGHT) * row + MARGIN + HEIGHT // 2


                pg.draw.rect(window,
                            color,
                            [(MARGIN + WIDTH) * column + MARGIN,
                            (MARGIN + HEIGHT) * row + MARGIN,
                            WIDTH,
                            HEIGHT])



    def create_backend_grid(self):
        grid = self.grid
        print(grid)

    def check_for_click(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            x_pos, y_pos = pg.mouse.get_pos()
            column = x_pos // (WIDTH + MARGIN)
            row = y_pos // (HEIGHT + MARGIN)
            self.grid[row][column] = 1

    def validate_placement(self):
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):
                self.grid[row][column] 

@dataclass
class Ship:
    length: int
    amount: int = 1






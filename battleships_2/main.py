import main_battle_classes as bc
from dataclasses import dataclass
import pygame as pg


pg.init()

def main():
    grid = bc.Grid()

    run = True
    while run:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                run = False
            
            grid.check_for_click(event)

        grid.create_gui_grid()
        grid.create_backend_grid()
        pg.display.flip()

    pg.quit()


main()
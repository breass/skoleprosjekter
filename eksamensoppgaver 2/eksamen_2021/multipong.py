import pygame as pg
import sys, time
from classes import *

pg.init()


class Game:
    def __init__(self, screen: pg.Surface):
        self.screen = screen
        self.screen_rect = self.screen.get_rect()

        self.padel = Padel(
            self.screen, (100, 10), self.screen_rect.midbottom, pg.math.Vector2(350, 0)
        )
        self.padel_group = pg.sprite.GroupSingle(self.padel)
        
        self.ball = Ball(
            self.screen,
            (50, 50),
            self.screen_rect.center,
            pg.math.Vector2(200 * rd.choice((-1, 1)), 200),
            self.padel.rect,
        )
        self.balls = pg.sprite.Group(self.ball)

    def run(self, dt):
        self.update(dt)
        self.draw()

    def update(self, dt):
        self.padel.update(dt, self.balls)
        self.balls.update(dt)

    def draw(self):
        self.screen.fill("red")

        self.padel_group.draw(self.screen)
        self.balls.draw(self.screen)


screen = pg.display.set_mode((500, 750))
game = Game(screen)
clock = pg.time.Clock()
prev_time = time.time()

while True:
    dt = time.time() - prev_time
    prev_time = time.time()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    game.run(dt)

    pg.display.update()
    clock.tick(60)

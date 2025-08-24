import pygame as pg
import random as rd
import sys, time
from agility_classes import *

pg.init()


class Game:
    def __init__(self, screen: pg.Surface, font: pg.font.Font) -> None:
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.font = font

        self.initiate_court()

        self.radius = 20
        self.player = Player(
            screen,
            self.radius,
            (self.screen_rect.centerx - self.radius / 2, 0 + self.radius),
            (200, 200),
            (255, 0, 0),
        )
        self.player_group = pg.sprite.GroupSingle(self.player)

        self.obstacles = pg.sprite.Group()
        self.generate_obstacles(5)

    def run(self, dt: float) -> None:
        self.update(dt)
        self.draw()

    def update(self, dt: float) -> None:
        self.player_group.update(dt)
        self.obstacles.update(dt)

        if self.collision():
            pg.quit()

        self.check_for_points()

    def initiate_court(self) -> None:
        self.lower_point_available = True
        self.upper_point_available = False

        self.margin = self.screen_rect.height / 5
        self.upper_limit = self.screen_rect.top + self.margin
        self.lower_limit = self.screen_rect.bottom - self.margin

        self.points = 0

    def generate_obstacles(self, amount: int) -> None:
        for _ in range(amount):
            radius = 25
            velocity = (200, 0)
            color = (255, 255, rd.randint(0, 255))

            x = rd.randint(0 + radius, self.screen_rect.width - radius)
            y = rd.randint(self.upper_limit, self.lower_limit)

            obstacle = Obstacle(self.screen, radius, (x, y), velocity, color)
            self.obstacles.add(obstacle)

    def collision(self) -> bool:
        for collision in pg.sprite.spritecollide(
            self.player, self.obstacles, False, collided=pg.sprite.collide_circle
        ):
            if collision:
                return True
        return False

    def check_for_points(self):
        if self.player.rect.top >= self.lower_limit and self.lower_point_available:
            self.points += 1

            self.lower_point_available = False
            self.upper_point_available = True

        elif self.player.rect.bottom <= self.upper_limit and self.upper_point_available:
            self.points += 1

            self.upper_point_available = False
            self.lower_point_available = True

    def draw(self) -> None:
        self.screen.fill("darkgrey")

        self.obstacles.draw(self.screen)
        self.player_group.draw(self.screen)

        score = self.font.render(f"POINTS: {self.points}", True, "white")
        self.screen.blit(score, self.screen_rect.topleft)


screen = pg.display.set_mode((750, 500))
font = pg.font.SysFont(pg.font.get_default_font(), 32, bold=True)
game = Game(screen, font)
clock = pg.time.Clock()
prev_time = time.time()


while True:
    dt = time.time() - prev_time
    prev_time = time.time()

    for event in pg.event.get():
        print(type(event))
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    game.run(dt)

    pg.display.update()
    clock.tick(144)

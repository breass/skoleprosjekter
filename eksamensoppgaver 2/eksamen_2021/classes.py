import pygame as pg
import random as rd
from pygame.locals import K_LEFT, K_RIGHT, K_SPACE


class GameObject(pg.sprite.Sprite):
    def __init__(
        self, screen: pg.Surface, size: tuple, pos: tuple, velocity: pg.math.Vector2
    ) -> None:
        super().__init__()

        self.screen = screen
        self.screen_rect = screen.get_rect()

        self.image = pg.Surface(size)
        self.rect = self.image.get_rect(center=pos)

        self.pos = pg.math.Vector2(self.rect.x, self.rect.y)
        self.velocity = velocity


class Padel(GameObject):
    def __init__(
        self, screen: pg.Surface, size: tuple, pos: tuple, velocity: pg.math.Vector2
    ) -> None:
        super().__init__(screen, size, pos, velocity)
        self.rect = self.image.get_rect(midbottom=pos)
        self.image.fill("white")

    def update(self, dt, balls):
        self.move(dt)
        self.add_ball(balls)

    def move(self, dt: float):
        keys = pg.key.get_pressed()

        if keys[K_RIGHT] and self.pos.x < self.screen_rect.width - self.rect.width:
            self.pos.x += self.velocity.x * dt

        if keys[K_LEFT] and self.pos.x > 0:
            self.pos.x -= self.velocity.x * dt

        self.rect.x = round(self.pos.x)

    def add_ball(self, balls):
        collision = False

        for ball in balls:
            if self.collision(ball):
                collision = True

        if collision:
            balls.add(
                Ball(
                    self.screen,
                    (50, 50),
                    self.screen_rect.center,
                    pg.math.Vector2(200 * rd.choice((-1, 1)), 200),
                    self.rect,
                )
            )

    def collision(self, ball) -> bool:
        collision_tolerance = 10

        if self.rect.colliderect(ball.rect):
            if (
                abs(self.rect.top - ball.rect.bottom) < collision_tolerance
                and ball.velocity.y > 0
            ):
                ball.rect.bottom = self.rect.top
                ball.velocity.y *= -1

            if (
                abs(self.rect.right - ball.rect.left) < collision_tolerance
                and ball.velocity.x < 0
            ):
                ball.left = self.rect.right
                ball.velocity.x *= -1

            if (
                abs(self.rect.left - ball.rect.right) < collision_tolerance
                and ball.velocity.x > 0
            ):
                ball.rect.right = self.rect.left
                ball.velocity.x *= -1

            return True


class Ball(GameObject):
    def __init__(
        self,
        screen: pg.Surface,
        size: tuple,
        pos: tuple,
        velocity: pg.math.Vector2,
        padel: Padel,
    ) -> None:
        super().__init__(screen, size, pos, velocity)
        self.padel = padel
        self.image.fill("blue")

    def update(self, dt: float) -> None:
        self.move(dt)
        self.contain()

    def move(self, dt) -> None:
        self.pos.x += self.velocity.x * dt
        self.pos.y += self.velocity.y * dt

        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)

    def contain(self) -> None:
        if self.rect.top <= 0:
            self.velocity.y *= -1

        if self.rect.right >= self.screen_rect.right or self.rect.left <= 0:
            self.velocity.x *= -1

        if self.rect.bottom >= self.screen_rect.bottom:
            pg.quit()
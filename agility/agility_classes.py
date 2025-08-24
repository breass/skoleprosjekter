import pygame as pg
import pygame.gfxdraw
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_DOWN


class Ball(pg.sprite.Sprite):
    def __init__(
        self, screen: pg.Surface, radius: int, pos: tuple, velocity: tuple, color: tuple
    ) -> None:
        super().__init__()

        self.screen = screen
        self.screen_rect = screen.get_rect()

        self.radius = radius
        self.color = color

        self.image = self.create_circular_image()
        self.rect = self.image.get_rect(topleft = pos)

        self.pos = pg.math.Vector2(self.rect.x, self.rect.y)
        self.velocity = pg.math.Vector2(velocity)


    def create_circular_image(self) -> pg.Surface:

        image = pg.Surface((self.radius * 2, self.radius * 2), pg.SRCALPHA)

        x = self.radius
        y = self.radius

        pg.gfxdraw.aacircle(image, x, y, self.radius - 1, self.color)
        pg.gfxdraw.filled_circle(image, x, y, self.radius - 1, self.color)

        return image


class Player(Ball):
    def __init__(self, screen: pg.Surface, radius: int, pos: tuple, velocity: tuple, color: tuple):
        super().__init__(screen, radius, pos, velocity, color)


    def update(self, dt: float) -> None:
        self.move(dt)
        self.contain()



    def move(self, dt: float) -> None: 
        pressed_keys = pg.key.get_pressed()

        if pressed_keys[K_UP] and self.pos.y >= 0:
            self.pos.y -= self.velocity.y * dt
            print("up")
            
        if pressed_keys[K_DOWN] and self.pos.y <= self.screen_rect.height - self.rect.height:
            self.pos.y += self.velocity.y * dt
            print("down")

        if pressed_keys[K_LEFT] and self.pos.x >= 0:
            self.pos.x -= self.velocity.x * dt
            print("LEft!")


        if pressed_keys[K_RIGHT] and self.pos.x <= self.screen_rect.width - self.rect.width:
            self.pos.x += self.velocity.x * dt
            print("Right")
        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)


    def contain(self) -> None:
        if self.rect.right >= self.screen_rect.right:
            self.rect.right = self.screen_rect.right
            # self.pos.x = self.screen.right - self.rect.width

        if self.rect.left <= 0:
            self.rect.left = 0
            # self.pos.x = 0
             
        if self.rect.bottom >= self.screen_rect.bottom:
            self.rect.bottom = self.screen_rect.bottom
            # self.pos.y = self.screen.bottom - self.rect.height
             
        if self.rect.top <= 0:
            self.rect.top = 0
            # self.pos.y = 0
                  




class Obstacle(Ball):
    def __init__(self, screen: pg.Surface, radius: int, pos: tuple, velocity: tuple, color: tuple):
        super().__init__(screen, radius, pos, velocity, color)


    def update(self, dt: float) -> None:
        self.move(dt)
        self.contain()

    
    def move(self, dt: float) -> None:
        self.pos.x += self.velocity.x * dt
        self.rect.x = round(self.pos.x)


    def contain(self) -> None:
        if self.rect.right >= self.screen_rect.right or self.rect.left <= 0:
            self.velocity.x *= -1










class ObjectMethods:


    def update(self, dt: float) -> None:
        self.move(dt)
        self.contain()


    def move(self, dt: int) -> None:
        """ Moves the objects rect.

            Adds the amount of pixels to be moved onto the objects
            posision attribute. Then declares the rects position
            attributes as the objects position attributes, but with
            rounded values. This is to avoid pygame only using the 
            leading integer. 

            Example: 
                self.rect.x += 2.5

                As pygame can't draw "between" pixels, the value becomes 2.
                This is wrong, as we'd like 2.5 rounded, which is 3.
                The object will just stand still if we don't have two position
                attributes.
        """

        self.pos.x += self.velocity.x * dt
        self.pos.y += self.velocity.y * dt

        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)


    def collision(self, other_object) -> bool:
        """ Collision between two rects. 
        
            Collision tolerance is the amount of disparity allowed 
            between the x- and y-coordinats of the colliding objects.
            Use a smaller number for more precise collision.
            With higher speeds, use a higher number, otherwise the
            objects might pass through.
        """
        
        collision_tolerance = 10

        if self.rect.colliderect(other_object.rect):
            if (
                abs(self.rect.top - other_object.rect.bottom) < collision_tolerance
                and other_object.velocity.y > 0
            ):
                other_object.rect.bottom = self.rect.top
                other_object.velocity.y *= -1

            if (
                abs(self.rect.right - other_object.rect.left) < collision_tolerance
                and other_object.velocity.x < 0
            ):
                other_object.left = self.rect.right
                other_object.velocity.x *= -1

            if (
                abs(self.rect.left - other_object.rect.right) < collision_tolerance
                and other_object.velocity.x > 0
            ):
                other_object.rect.right = self.rect.left
                other_object.velocity.x *= -1

            return True


    def contain(self) -> None:
        """ Contains the rect inside of the screens boundaries. 

            Reverses the movement if it hit's the edges.
            Replace velocity with position, and make it equal
            the screens edge to contain it without moving it.
        """

        if self.rect.top <= 0 and self.rect.bottom >= self.screen_rect.bottom:
            self.velocity.y *= -1

        if self.rect.right >= self.screen_rect.right or self.rect.left <= 0:
            self.velocity.x *= -1

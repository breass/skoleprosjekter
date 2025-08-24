import pygame as pg
import random as rd


class Cloud:
    def __init__(self, x_pos: int, y_pos: int, speed: int = 1):
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.speed = speed


class Background:
    def __init__(self) -> None:
        self.get_cloud_position(3)
        pass

    def draw_background(self, screen) -> None:
        """ Draws all the background images. """

        background_sky = pg.image.load("mario_background_clear.png")
        background_sky = pg.transform.scale(
            background_sky, (screen.get_width(), screen.get_height())
        )
        screen.blit(background_sky, (0, 0))

        self.draw_clouds()
        self.move_clouds()
        self.generate_clouds()

    def get_cloud_position(self, amount: int, screen) -> None:
        """ Generates random x-y positions for the amount of clouds chosen. """

        self.clouds = [
            Cloud(rd.randint(0, self.screen.get_width - 100), rd.randint(0,  - 400))
            for _ in range(amount)
        ]

    def draw_clouds(self) -> None:
        """ Draws the clouds to the screen. """

        cloud_image = pg.image.load("cloud.png")
        for cloud in self.clouds:
            screen.blit(cloud_image, (cloud.x_pos, cloud.y_pos))

    def move_clouds(self) -> None:
        """ Moves the clouds towards the left. """

        for cloud in self.clouds:
            cloud.x_pos -= cloud.speed

    def generate_clouds(self) -> None:
        """ Generates new positions for the clouds after the initial positioning. """

        for cloud in self.clouds:
            if cloud.x_pos + 150 < 0:
                cloud.x_pos = SCREEN_WIDTH + 150
                cloud.y_pos = rd.randint(0, FLOOR_HEIGHT - 400)



class Player:
    """ Class for player instances, which the user controls. """

    def __init__(self, x_pos: int, y_pos: int, y_speed: int, horz_size: int, vert_size: int) -> None:
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.y_speed = y_speed
        self.horz_size = horz_size
        self.vert_size = vert_size

    def draw_player(self) -> None:
        """ Draws the player to the screen. """

        self.player_object = pg.Rect(
            self.x_pos, self.y_pos, self.horz_size, self.vert_size
        )

        avatar = pg.image.load("mario_bullet_8bit.png")
        avatar = pg.transform.scale(
            avatar, (self.player_object.width, self.player_object.height)
        )

        screen.blit(avatar, self.player_object.topleft)

    def move_player(self, pressed_keys: list[bool]) -> None:
        """ Moves the player. """

        if pressed_keys[K_UP] and self.y_pos >= 0:
            self.y_pos -= self.y_speed

        if pressed_keys[K_DOWN] and self.y_pos <= FLOOR_HEIGHT - self.vert_size:
            self.y_pos += self.y_speed


# class Obstacle:
#     """ Class for obstacles that the player can collide with. """
#     x_pos: int
#     y_pos: int
#     speed: int

#     def draw_obstacle(self) -> None:
#         """ Draws the obstacle to the screen. """

#         self.width = 200
#         self.size_of_gap = player.vert_size + 50

#         self.upper_pipe = pg.Rect(self.x_pos, 0, self.width, self.y_pos)
#         upper_pipe_image = pg.image.load("mario_upper_pipe.png")
#         upper_pipe_image = pg.transform.scale(
#             upper_pipe_image, (self.width, SCREEN_HEIGHT)
#         )
#         screen.blit(
#             upper_pipe_image,
#             (
#                 self.upper_pipe.bottomleft[0],
#                 self.upper_pipe.bottomleft[1] - SCREEN_HEIGHT,
#             ),
#         )

#         self.lower_pipe = pg.Rect(
#             self.x_pos, self.y_pos + self.size_of_gap, self.width, SCREEN_HEIGHT
#         )
#         lower_pipe_image = pg.image.load("mario_pipe.png")
#         lower_pipe_image = pg.transform.scale(
#             lower_pipe_image, (self.width, SCREEN_HEIGHT)
#         )
#         screen.blit(lower_pipe_image, self.lower_pipe.topleft)

#     def move_obstacle(self) -> None:
#         """ Moves the obstacle. """

#         self.x_pos -= self.speed

#     def generate(self, obstacle) -> None:
#         """ Genereates obstacles, moves the obstacle from the left side of the screen to the right. """

#         if obstacle.x_pos + obstacle.width < 0:
#             obstacle.x_pos = SCREEN_WIDTH
#             obstacle.y_pos = rd.randint(50, FLOOR_HEIGHT - self.size_of_gap)
#             obstacle.speed += 0.5

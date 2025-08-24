import pygame as pg
import random as rd
from dataclasses import dataclass
from pygame.locals import K_UP, K_DOWN, K_LEFT, K_RIGHT, K_SPACE

#  Positions

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 750

MID_SCREEN = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
FLOOR_HEIGHT = SCREEN_HEIGHT - (SCREEN_HEIGHT // 7.5)

#  Screen

pg.init()
screen = pg.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])

#  Fonts

score_font = pg.font.SysFont("SuperPlumberBrothers", 40)
game_over_font = pg.font.SysFont("SuperPlumberBrothers", 150)
go_sub_font = pg.font.SysFont("SuperPlumberBrothers", 100)


@dataclass
class Cloud:
    x_pos: int
    y_pos: int
    speed: int = 1


@dataclass
class Background:
    def draw_background(self) -> None:
        """Draws all the background images."""

        background_sky = pg.image.load("mario_background_clear.png")
        background_sky = pg.transform.scale(
            background_sky, (SCREEN_WIDTH, SCREEN_HEIGHT)
        )
        screen.blit(background_sky, (0, 0))

        self.draw_clouds()
        self.move_clouds()
        self.generate_clouds()

    def get_cloud_position(self, amount: int) -> None:
        """Generates random x-y positions for the amount of clouds chosen."""

        self.clouds = [
            Cloud(rd.randint(0, SCREEN_WIDTH - 100), rd.randint(0, FLOOR_HEIGHT - 400))
            for _ in range(amount)
        ]

    def draw_clouds(self) -> None:
        """Draws the clouds to the screen."""

        cloud_image = pg.image.load("cloud.png")
        for cloud in self.clouds:
            screen.blit(cloud_image, (cloud.x_pos, cloud.y_pos))

    def move_clouds(self) -> None:
        """Moves the clouds towards the left."""

        for cloud in self.clouds:
            cloud.x_pos -= cloud.speed

    def generate_clouds(self) -> None:
        """Generates new positions for the clouds after the initial positioning."""

        for cloud in self.clouds:
            if cloud.x_pos + 150 < 0:
                cloud.x_pos = SCREEN_WIDTH + 150
                cloud.y_pos = rd.randint(0, FLOOR_HEIGHT - 400)


@dataclass
class Player:
    """Class for player instances, which the user controls."""

    x_pos: int
    y_pos: int
    y_speed: int
    horz_size: int
    vert_size: int

    def draw_player(self) -> None:
        """Draws the player to the screen."""

        self.player_object = pg.Rect(
            self.x_pos, self.y_pos, self.horz_size, self.vert_size
        )

        avatar = pg.image.load("mario_bullet_8bit.png")
        avatar = pg.transform.scale(
            avatar, (self.player_object.width, self.player_object.height)
        )

        screen.blit(avatar, self.player_object.topleft)

    def move_player(self, pressed_keys: list[bool]) -> None:
        """Moves the player."""

        if pressed_keys[K_UP] and self.y_pos >= 0:
            self.y_pos -= self.y_speed

        if pressed_keys[K_DOWN] and self.y_pos <= FLOOR_HEIGHT - self.vert_size:
            self.y_pos += self.y_speed


@dataclass
class Obstacle:
    """Class for obstacles that the player can collide with."""

    x_pos: int
    y_pos: int
    speed: int

    def draw_obstacle(self) -> None:
        """Draws the obstacle to the screen."""

        self.width = 200
        self.size_of_gap = player.vert_size + 50

        self.upper_pipe = pg.Rect(self.x_pos, 0, self.width, self.y_pos)
        upper_pipe_image = pg.image.load("mario_upper_pipe.png")
        upper_pipe_image = pg.transform.scale(
            upper_pipe_image, (self.width, SCREEN_HEIGHT)
        )
        screen.blit(
            upper_pipe_image,
            (
                self.upper_pipe.bottomleft[0],
                self.upper_pipe.bottomleft[1] - SCREEN_HEIGHT,
            ),
        )

        self.lower_pipe = pg.Rect(
            self.x_pos, self.y_pos + self.size_of_gap, self.width, SCREEN_HEIGHT
        )
        lower_pipe_image = pg.image.load("mario_pipe.png")
        lower_pipe_image = pg.transform.scale(
            lower_pipe_image, (self.width, SCREEN_HEIGHT)
        )
        screen.blit(lower_pipe_image, self.lower_pipe.topleft)

    def move_obstacle(self) -> None:
        """Moves the obstacle."""

        self.x_pos -= self.speed

    def generate(self, obstacle) -> None:
        """Genereates obstacles, moves the obstacle from the left side of the screen to the right."""

        if obstacle.x_pos + obstacle.width < 0:
            obstacle.x_pos = SCREEN_WIDTH
            obstacle.y_pos = rd.randint(50, FLOOR_HEIGHT - self.size_of_gap)
            obstacle.speed += 0.5


@dataclass
class GameLogic:
    score: int = 0

    def object_collision(self, player, obstacle) -> bool:
        """Checks if a player-instance collides with a obstacle-instance."""

        return player.player_object.colliderect(
            obstacle.upper_pipe
        ) or player.player_object.colliderect(obstacle.lower_pipe)

    def keep_score(self, player, obstacle) -> None:
        """Updates the score and draws it to the screen."""

        score_image = score_font.render(f"SCORE {game.score}", True, "white")
        score_bold_image = score_font.render(f"SCORE {game.score}", True, "black")

        screen.blit(score_bold_image, (13, 13))
        screen.blit(score_image, (10, 10))

        obstacle_pos = int(obstacle.x_pos + obstacle.width)

        if (obstacle_pos - obstacle.speed) <= player.x_pos < obstacle_pos:
            self.score += 1


def start_screen() -> None:

    mascot = pg.image.load("mario_bullet_8bit.png")
    mascot = pg.transform.scale(mascot, (player.horz_size, player.vert_size))

    while True:

        screen.blit(mascot, mascot.get_rect(center=screen.get_rect().center))
        pg.display.flip()

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    gameplay()

                elif event.key == pg.K_q:
                    pg.quit()

                elif event.key == pg.K_r:
                    gameplay()


def gameplay() -> None:
    """Calls all the methods for the game to run."""

    pressed_keys = pg.key.get_pressed()

    background.draw_background()

    obstacle.draw_obstacle()
    obstacle.move_obstacle()
    obstacle.generate(obstacle)

    player.draw_player()
    player.move_player(pressed_keys)

    game.keep_score(player, obstacle)

    if game.object_collision(player, obstacle):
        end_screen()

    pg.display.flip()


def end_screen() -> None:
    """Screen that is called when a player collides with an object."""

    full_screen = pg.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)

    end_message = "GAME OVER"
    end_message_center = (full_screen.center[0], full_screen.center[1] - 100)
    end_message_surface = game_over_font.render(end_message, True, "white")
    end_message_rect = end_message_surface.get_rect(center=end_message_center)

    restart_message = "Press SPACE to restart"
    restart_message_center = (full_screen.center[0], full_screen.center[1] + 100)
    restart_message_surface = go_sub_font.render(restart_message, True, "white")
    restart_message_rect = restart_message_surface.get_rect(
        center=restart_message_center
    )

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    main()

                elif event.key == pg.K_q:
                    pg.quit()

                elif event.key == pg.K_r:
                    main()

        pg.draw.rect(screen, "red", full_screen)

        screen.blit(end_message_surface, end_message_rect)
        screen.blit(restart_message_surface, restart_message_rect)

        pg.display.flip()


def start_positions() -> None:
    """Global variables that are used throughout the code, generated every time main() is called."""

    global x_pos
    x_pos = SCREEN_WIDTH // 4
    global y_pos
    y_pos = SCREEN_HEIGHT // 2
    global background
    background = Background()
    global game
    game = GameLogic()
    global player
    player = Player(x_pos, y_pos, 5, 100, 100)
    global obstacle
    obstacle = Obstacle(SCREEN_WIDTH, 100, 2)

    background.get_cloud_position(5)


def main() -> None:
    """Runs the game, calls all other functions."""

    start_positions()
    #  Game loop
    run = True

    while run:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                run = False
        gameplay()

    pg.quit()


main()

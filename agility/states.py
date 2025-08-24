
import pygame, sys, random
from agility_classes import Player, Obstacle
from typing import Any


class State:
    pass


class State:
    def __init__(self) -> None:
        self.done = False
        self.quit = False

        self.next_state = None
        self.persist = {}

        self.screen_rect = pygame.display.get_surface().get_rect()

        self.font = pygame.font.Font(None, 24)
        self.all_sprites = pygame.sprite.Group()


    def startup(self, persistent: dict[Any]) -> None:
        self.persist = persistent        


    def get_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.QUIT:
            self.quit = True

    
    def update(self, dt: float) -> None:
        all_sprites.update(dt)
        

    def draw(self, screen: pygame.Surface) -> None:
        all_sprites.draw(screen)
        

class Menu(State):
    def __init__(self):
        super().__init__()
        self.next_state = "GAMEPLAY"


    def startup(self, persistent: dict[Any]) -> None:
        self.start_game = self.font.render("START GAME", True, "white")
        self.start_game_rect = self.start_game.get_rect(center = self.screen_rect.center)


    def update(self, dt: float) -> None:
        if self.start_game_rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            self.done = True


    def draw(self, screen: pygame.Surface) -> None:
        screen.fill("black")
        screen.blit(self.start_game, self.start_game_rect)


class Gameplay(State):
    def __init__(self):
        super().__init__()
        self.next_state = "GAME_OVER"
        self.initiate_court()

        screen = pygame.display.get_surface()
        pos = (self.screen_rect.centerx, self.screen_rect.top + 200)
        self.player = Player(screen, 25, pos, (200, 200), (0, 255, 0))
        
        self.obstacles = pygame.sprite.Group()
        self.generate_obstacles(5)

        self.all_sprites.add(self.player)


    def update(self, dt: float) -> None:
        self.all_sprites.update(dt)

        if self.collision():
            self.persist["SCORE"] = self.points
            print(self.persist)
            self.done = True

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
            color = (255, 255, random.randint(0, 255))
            screen = pygame.display.get_surface()

            x = random.randint(0 + radius, self.screen_rect.width - radius)
            y = random.randint(self.upper_limit, self.lower_limit)

            obstacle = Obstacle(screen, radius, (x, y), velocity, color)
            self.obstacles.add(obstacle)
            self.all_sprites.add(obstacle)


    def collision(self) -> bool:
        for collision in pygame.sprite.spritecollide(self.player, self.obstacles, False, collided = pygame.sprite.collide_circle):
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


    def draw(self, screen: pygame.Surface) -> None:
        screen.fill("darkgrey")
        self.all_sprites.draw(screen)

        score = self.font.render(f"POINTS: {self.points}", True, "white")
        screen.blit(score, self.screen_rect.topleft)


class GameOver(State):
    def __init__(self):
        super().__init__()
        self.next_state = "GAMEPLAY"

    def startup(self, persistent: dict[Any]) -> None:

        self.game_over = self.font.render("GAME OVER", True, "white")
        self.game_over_rect = self.game_over.get_rect(center = self.screen_rect.center)

        self.play_again = self.font.render("PLAY AGAIN", True, "white")
        self.play_again_rect = self.play_again.get_rect(center = (self.game_over_rect.centerx, self.game_over_rect.centery + self.game_over_rect.height))

        score = self.persist["SCORE"]
        self.score = self.font.render(f"SCORE: {score}", True, "white")
        self.score_rect = self.score.get_rect(topleft = self.screen_rect.topleft)

    def update(self, dt: float) -> None:
        if self.play_again_rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed():
            print("Yep!")
            self.done = True


    def draw(self, screen: pygame.Surface) -> None:
        screen.fill("red")

        screen.blit(self.game_over, self.game_over_rect)
        screen.blit(self.play_again, self.play_again_rect)
        screen.blit(self.score, self.score_rect)

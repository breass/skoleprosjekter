
from states import Menu, Gameplay, GameOver
from typing import Type, Any
import pygame, time, sys


class Game:
    def __init__(self, screen: pygame.Surface, states: dict[Type[Any]], start_state: str) -> None:
        self.screen = screen

        self.states = states
        self.state_name = start_state
        self.state = self.states[self.state_name]

        self.done = False
        self.previous_time = time.time()
        self.state.startup(None)


    def run(self) -> None:
        while not self.done:
            dt = self.previous_time - time.time()
            self.previous_time = time.time()

            self.get_event()
            self.update(dt)
            self.draw()

            pygame.display.update()
            

    def get_event(self) -> None:
        for event in pygame.event.get():
            self.state.get_event(event)

    
    def update(self, dt: float) -> None:
        if self.state.quit:
            self.done = True

        elif self.state.done:
            self.flip_state()

        self.state.update(dt)

        
    def flip_state(self) -> None:
        self.state.done = False
        self.state_name = self.state.next_state

        self.state = self.states[self.state_name]
        self.state.startup(self.state.persist)
    
    
    def draw(self) -> None:
        self.state.draw(self.screen)







if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode((1000, 750))
    states = {
            "MENU": Menu(), 
            "GAMEPLAY": Gameplay(), 
            "GAME_OVER": GameOver()
            }

    game = Game(screen, states, "MENU")
    game.run()
    pygame.quit()
    sys.exit()

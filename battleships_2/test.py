import pygame, sys
from pygame.locals import *

pygame.init()
screen = pygame.display.set_mode((600, 400))

font = pygame.font.SysFont("Verdana", 20)
clock = pygame.time.Clock()

FPS = 60

white = (255, 255, 255)
black = (0, 0, 0)

class Player(pygame.Surface):
	
	def __init__(self):
		super().__init__((40, 40))
		self.fill(white)
		self.rect = self.get_rect()
		self.vel = 5
		
	def move(self):
		self.rect.x += self.vel
		if self.rect.x >= 600 or self.rect.x <= 0:
			self.vel *= -1
			
	def draw(self, surf):
		surf.blit(self, self.rect)
		
class GameState(object):
	
	def __init__(self):
		self.done = False
	
	def start(self):
		pass
	
	def update(self):
		pass
	
	def get_event(self, event):
		pass
	
	def draw(self, surf):
		pass

class Menu(GameState):
	
	def __init__(self):
		super().__init__()
		self.item1 = font.render("item1", True, white)
		self.item2 = font.render("item2", True, white)
		self.next_state = "Game"

	def start(self):
		pass
		
	def update(self):
		pass
		
	def get_event(self, event):
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_a:
				self.done = True
	
	def update(self):
		pass

	def draw(self, surf):
		surf.fill(black)
		surf.blit(self.item1, (100, 100))
		surf.blit(self.item2, (100, 140))
		
class Game(GameState):
	
	def __init__(self):
		super().__init__()
		self.player = Player()
		self.next_state = "HighScores"
	
	def start(self):
		pass
		
	def update(self):
		self.player.move()
		
	def get_event(self, event):
		if event.type == pygame.KEYDOWN:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_a:
					self.done = True

	def draw(self, surf):
		surf.fill(black)
		self.player.draw(surf)

class HighScores(GameState):
	
	def __init__(self):
		super().__init__()
		self.item1 = font.render("high1", True, white)
		self.item2 = font.render("high2", True, white)
		self.next_state = "Menu"
		
	def start(self):
		pass
		
	def update(self):
		pass
		
	def get_event(self, event):
		if event.type == pygame.KEYDOWN:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_a:
					self.done = True
		
	def draw(self, surf):
		surf.fill(black)
		surf.blit(self.item1, (100, 100))
		surf.blit(self.item2, (100, 140))		

class GameRunner():
	
	def __init__(self, screen, states, start_state):
		
		self.screen = screen
		self.states = states
		self.start_state = start_state
		self.state = self.states[self.start_state]
		self.run()

	def run(self):
		running = True
		while running:
			self.get_events()
			self.update()
			self.draw()
			
	def get_events(self):
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				self.quit()
				
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_q:
					self.quit()
										
			self.state.get_event(event)
			
	def update(self):
		self.state.update()
		if self.state.done:
			self.next_state()
		
	def next_state(self):
		next_state = self.state.next_state
		self.state.done = False
		self.state_name = next_state
		self.state = self.states[self.state_name]
		self.state.start()

	def quit(self):
		pygame.quit()
		sys.exit()

	def draw(self):
		self.state.draw(self.screen)
		pygame.display.update()
		
if __name__=="__main__":		
	states = {
			"Menu": Menu(),
			"Game": Game(),
			"HighScores" : HighScores()
			 }

game = GameRunner(screen, states, "Menu")
import pygame
from wumpus.config import FPS


class Session:

    def __init__(self):
        self.name = ""
        self.size = 6
        self.mode = "human"
        self.seed = 1
        self.world = None
        self.player = None


class Screen:

    def __init__(self, window, clock, session):
        self.window = window
        self.clock = clock
        self.session = session
        self.nextScreen = None


    def goTo(self, screenName): self.nextScreen = screenName


    def handle(self, event): pass


    def update(self): pass


    def draw(self): pass


    def run(self):
        while self.nextScreen is None:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: return "quit"
                self.handle(event)
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(FPS)
        return self.nextScreen

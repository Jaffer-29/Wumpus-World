import pygame
from wumpus.assets import startWindow
from wumpus.screen import Session
from wumpus.menu_window import MenuScreen
from wumpus.game_window import GameScreen
from wumpus.agent_window import AgentScreen
from wumpus.end_window import EndScreen

SCREENS = {"menu": MenuScreen,
           "human": GameScreen,
           "agent": AgentScreen,
           "end": EndScreen
           }


class Game:

    def __init__(self):
        self.window, self.clock = startWindow("Wumpus World")
        self.session = Session()


    def run(self):
        current = "menu"
        while current != "quit":
            screen = SCREENS[current](self.window, self.clock, self.session)
            current = screen.run()
        pygame.quit()


if __name__ == "__main__":
    Game().run()

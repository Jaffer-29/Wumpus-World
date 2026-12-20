import random
import pygame
from wumpus.assets import image, font, startWindow
from wumpus.config import *
from wumpus.play_screen import PlayScreen
from wumpus.screen import Session
from wumpus.ui import text, box, senseChip
from wumpus.world import name

KEYS = {pygame.K_UP: "forward",
        pygame.K_LEFT: "left",
        pygame.K_RIGHT: "right",
        pygame.K_g: "grab",
        pygame.K_SPACE: "shoot",
        pygame.K_c: "climb"
        }

MAP_CARD = pygame.Rect(24, 80, 598, 632)


class GameScreen(PlayScreen):

    def __init__(self, window, clock, session):
        super().__init__(window, clock, session)
        self.log = [[0, "You climb down into the dark cave at (1,1)."]]


    def handle(self, event):
        super().handle(event)
        if event.type != pygame.KEYDOWN: return
        if event.key == pygame.K_p: self.paused = not self.paused

        if event.key in KEYS and not self.paused and not self.player.over:
            action = KEYS[event.key]
            message = self.doAction(action)
            if action not in ("left", "right"): self.log.append([self.player.actions, message])


    def drawStatus(self):
        player = self.player
        status = ("You are at " + name(player.square()) + " facing " + DIRECTION_NAMES[player.direction]
                  + "   ·   Explored " + str(len(player.visited)) + " / " + str(self.world.size ** 2))
        text(self.window, status, "pixel", 14, MUTED, MAP_CARD.centerx, MAP_CARD.bottom - 24, True)


    def drawSensors(self):
        percepts = self.world.percepts(self.player)
        box(self.window, pygame.Rect(624, 80, 632, 166))
        self.window.blit(font("title", 12).render("Sensor", True, TEXT), (645, 101))
        text(self.window, "Percepts on this square", "pixel", 13, MUTED, 1078, 101)
        for i, sense in enumerate(SENSES):
            senseChip(self.window, pygame.Rect(646 + i * 120, 130, 110, 96), sense, percepts[sense[0]])


    def drawInventory(self):
        window, player = self.window, self.player
        box(window, pygame.Rect(624, 260, 330, 92))

        pygame.draw.rect(window, CARD, (646, 280, 56, 56), border_radius=10)
        pygame.draw.rect(window, CARD_EDGE, (646, 280, 56, 56), 2, border_radius=10)
        window.blit(image("arrow", 36), (656, 290))
        text(window, "ARROW", "pixel", 12, MUTED, 712, 286)
        text(window, "x " + str(player.arrows), "pixel", 20, TEXT, 712, 304)

        found = player.hasGold
        pygame.draw.rect(window, CARD, (772, 280, 56, 56), border_radius=10)
        pygame.draw.rect(window, GOLD if found else CARD_EDGE, (772, 280, 56, 56), 2, border_radius=10)
        window.blit(image("gold", 36, 255 if found else 60), (782, 290))
        text(window, "GOLD", "pixel", 12, MUTED, 838, 286)
        text(window, "Found!" if found else "None", "pixel", 20, GOLD if found else DIM, 838, 304)

        box(window, pygame.Rect(968, 260, 288, 92), (29, 22, 48), ORANGE)
        text(window, "Human Mode", "body", 15, ORANGE, 990, 296)


    def drawLog(self):
        box(self.window, pygame.Rect(624, 380, 632, 142))
        self.window.blit(font("title", 12).render("Log Implementation", True, TEXT), (645, 401))
        for i, (number, words) in enumerate(reversed(self.log[-4:])):
            text(self.window, "#" + str(number), "body", 14, DIM, 645, 428 + i * 23)
            text(self.window, words, "body", 14, TEXT if i == 0 else LIGHT, 686, 428 + i * 23)


    def draw(self):
        self.window.blit(self.scene, (0, 0))
        self.drawTopBar()
        self.drawMapCard(MAP_CARD, GAME_TILE[self.world.size])
        self.drawStatus()
        self.drawSensors()
        self.drawInventory()
        self.drawLog()
        self.drawPaused()


if __name__ == "__main__":
    window, clock = startWindow("Wumpus World - Game")
    session = Session()
    session.seed = random.randint(1, 9999)
    print("Next screen:", GameScreen(window, clock, session).run())
    pygame.quit()

import random
import pygame
from wumpus.assets import font, play, startWindow
from wumpus.config import *
from wumpus.map_view import drawMap, mapSize
from wumpus.screen import Screen, Session
from wumpus.ui import text, button, chip, seeThrough, clicked
from wumpus.world import World, Player

WIN_CARD = pygame.Rect(0, 0, 528, 358)
LOSE_CARD = pygame.Rect(0, 0, 530, 276)
WIN_CARD.center = (WIDTH // 2, HEIGHT // 2)
LOSE_CARD.center = (WIDTH // 2, HEIGHT // 2)
TITLES = {"Wumpus": ["EATEN BY THE WUMPUS"], "Pit": ["FELL INTO A PIT"], "": ["LEFT WITHOUT GOLD"]}


class EndScreen(Screen):

    def __init__(self, window, clock, session):
        super().__init__(window, clock, session)
        self.player = session.player
        self.won = self.player.result == "win"
        self.picture = self.makeBackground(session.world)
        self.buttons = self.makeButtons()


    def makeBackground(self, world):
        picture = pygame.Surface((WIDTH, HEIGHT))
        picture.fill(BG)
        tile = GAME_TILE[world.size]
        size = mapSize(world.size, tile)
        drawMap(picture, world, self.player, WIDTH // 2 - size // 2, HEIGHT // 2 - size // 2, tile, "reveal")

        small = pygame.transform.smoothscale(picture, (WIDTH // 8, HEIGHT // 8))
        picture = pygame.transform.smoothscale(small, (WIDTH, HEIGHT))
        darkness = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        darkness.fill(BG + (195,))
        picture.blit(darkness, (0, 0))
        return picture


    def makeButtons(self):
        if self.won:
            x, y = WIN_CARD.x, WIN_CARD.y
            return [[pygame.Rect(x + 30, y + 275, 468, 52), "Play again", "gold", "menu"]]

        x, y = LOSE_CARD.x, LOSE_CARD.y
        return [[pygame.Rect(x + 31, y + 194, 273, 52), "Try again", "pink", "again"],
                [pygame.Rect(x + 315, y + 194, 100, 52), "New cave", "dark", "new"],
                [pygame.Rect(x + 426, y + 194, 73, 52), "Menu", "dark", "menu"]
                ]


    def choose(self, choice):
        play("click")
        if choice == "menu": return self.goTo("menu")
        if choice == "new": self.session.seed = random.randint(1, 9999)
        self.goTo(self.session.mode)


    def handle(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN: self.choose(self.buttons[0][3])
        for rect, words, style, choice in self.buttons:
            if clicked(rect, event): self.choose(choice)


    def drawCard(self, card, edge, shadow, fill):
        for i in range(6): seeThrough(self.window, card.inflate(60 - i * 10, 60 - i * 10), edge, 8, 30)
        pygame.draw.rect(self.window, shadow, card.move(0, 8), border_radius=20)
        pygame.draw.rect(self.window, fill, card, border_radius=20)
        pygame.draw.rect(self.window, edge, card, 3, border_radius=20)


    def drawTitle(self, lines, x, y, size, color, shadow):
        for line in lines:
            self.window.blit(font("title", size).render(line, True, shadow), (x, y + 4))
            self.window.blit(font("title", size).render(line, True, color), (x, y))
            y += font("title", size).get_height() + 2


    def drawStats(self, x, y, stats, fill, labelColor):
        for i, (label, value, color) in enumerate(stats):
            left = x + i * 120
            pygame.draw.rect(self.window, fill, (left, y, 110, 72), border_radius=12)
            text(self.window, label, "pixel", 12, labelColor, left + 12, y + 14)
            text(self.window, value, "pixel", 22, color, left + 12, y + 36)


    def draw(self):
        player = self.player
        explored = str(len(player.visited)) + "/" + str(self.session.world.size ** 2)
        self.window.blit(self.picture, (0, 0))

        if self.won:
            x, y = WIN_CARD.x + 30, WIN_CARD.y
            self.drawCard(WIN_CARD, GOLD, GOLD_DARK, (23, 18, 31))
            chip(self.window, x, y + 31, "VICTORY", GOLD, INK, 11)
            self.drawTitle(["YOU ESCAPED FROM", "THE CAVE!"], x, y + 62, 24, GOLD, GOLD_DARK)
            self.drawStats(x, y + 154, [["SCORE", "+" + str(player.score), GOLD], ["ACTIONS", player.actions, TEXT],
                                      ["ARROW", "Kept" if player.arrows else "Used", TEXT], ["EXPLORED", explored, TEXT]], (34, 27, 48), MUTED)
        else:
            x, y = LOSE_CARD.x + 31, LOSE_CARD.y
            self.drawCard(LOSE_CARD, RED, RED_DARK, (28, 17, 24))
            chip(self.window, x, y + 31, "DEFEAT", PINK, INK, 11)
            self.drawTitle(TITLES[player.cause], x, y + 62, 20, PINK, RED_DARK)
            self.drawStats(x, y + 105, [["SCORE", player.score, PINK], ["ACTIONS", player.actions, TEXT],
                                      ["CAUSE", player.cause or "Climbed", TEXT], ["EXPLORED", explored, TEXT]], (42, 24, 34), (201, 167, 180))

        for rect, words, style, choice in self.buttons: button(self.window, rect, words, style, 16)


if __name__ == "__main__":
    window, clock = startWindow("Wumpus World - End")
    session = Session()
    session.world = World(6, 4417)
    session.player = Player()
    session.player.visited = {(1, 1), (2, 1), (2, 2), (3, 2), (2, 3)}
    session.player.actions, session.player.score, session.player.hasGold = 14, 986, True
    session.player.end("win", "", 0)
    print("Next screen:", EndScreen(window, clock, session).run())
    pygame.quit()

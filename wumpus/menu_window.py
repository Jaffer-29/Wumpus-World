import random
import pygame
from wumpus.assets import image, font, play, startWindow
from wumpus.config import *
from wumpus.screen import Screen, Session
from wumpus.ui import text, box, button, isHover, clicked, shade

HAZARDS = {4: ["1 Wumpus", "3 pits"],
           6: ["1 Wumpus", "5 pits"],
           8: ["2 Wumpuses", "7 pits"]
           }

POPUPS = {"How to play": ["Find the gold, grab it and walk back to (1,1) to win.",
                          "Breeze means a pit is next to you. Stench means the Wumpus is.",
                          "UP forward   LEFT / RIGHT turn   G grab   SPACE shoot",
                          "C climbs out at (1,1) without the gold if you want to give up.",
                          "+1000 back home with gold, -1000 death, -1 each action, -10 arrow."],
          "Credits": ["Wumpus World: Interactive Edition",
                      "SP25-BCS-031  M. Jaffer",
                      "SP25-BCS-045  Shahid Aziz",
                      "SP25-BCS-020  Muneer Ahmed Mir",
                      "Made with Python and pygame-ce"],
          "Tileset": []
          }

TILESET = ["floor_a", "wall", "torch", "hero_right", "wumpus", "pit", "gold"]

SETUP_CARD = pygame.Rect(760, 64, 440, 516)
MODE_RECTS = {"human": pygame.Rect(786, 143, 189, 76), "agent": pygame.Rect(985, 143, 189, 76)}
SIZE_RECTS = {4: pygame.Rect(786, 259, 123, 72), 6: pygame.Rect(919, 259, 122, 72), 8: pygame.Rect(1051, 259, 123, 72)}
SIZE_NAMES = {4: "Classic", 6: "Explorer", 8: "Nightmare"}
NAME_BOX = pygame.Rect(786, 423, 298, 48)
ENTER_RECT = pygame.Rect(1094, 423, 80, 48)
START_RECT = pygame.Rect(786, 491, 388, 60)
NAV_RECTS = {"How to play": pygame.Rect(33, 316, 114, 40),
             "Tileset": pygame.Rect(158, 316, 82, 40),
             "Credits": pygame.Rect(251, 316, 87, 40)
             }


class MenuScreen(Screen):

    def __init__(self, window, clock, session):
        super().__init__(window, clock, session)
        self.scene = self.makeScene()
        self.typedName = session.name
        self.popup = ""
        self.message = ""


    def makeScene(self):
        scene = pygame.Surface((WIDTH, HEIGHT))
        for x in range(0, WIDTH, 64):
            for y in range(0, 592, 64): scene.blit(image("wall", 64), (x, y))
            for y in range(592, HEIGHT, 64): scene.blit(image("floor_a", 64), (x, y))

        for y in range(592):
            line = pygame.Surface((WIDTH, 1), pygame.SRCALPHA)
            line.fill(BG + (int(225 - 135 * y / 592),))
            scene.blit(line, (0, y))

        floorShade = pygame.Surface((WIDTH, 128), pygame.SRCALPHA)
        floorShade.fill(BG + (150,))
        scene.blit(floorShade, (0, 592))
        pygame.draw.line(scene, INK, (0, 592), (WIDTH, 592), 6)

        scene.blit(image("glow", 300), (360, 85))
        scene.blit(image("torch", 48), (612, 190))
        scene.blit(image("glow", 300), (-40, 380))
        pygame.draw.ellipse(scene, (0, 0, 0), (62, 582, 84, 14))
        scene.blit(image("hero_right", 112), (48, 474))
        return scene


    def saveName(self):
        self.session.name = self.typedName.strip()
        self.message = "Name saved: " + self.session.name
        play("click")


    def handle(self, event):
        if self.popup:
            if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE): self.popup = ""
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE: self.typedName = self.typedName[:-1]
            elif event.key == pygame.K_RETURN: self.saveName()
            elif event.unicode.isprintable() and event.unicode and len(self.typedName) < 14: self.typedName += event.unicode

        for mode, rect in MODE_RECTS.items():
            if clicked(rect, event):
                self.session.mode = mode
                play("click")

        for size, rect in SIZE_RECTS.items():
            if clicked(rect, event):
                self.session.size = size
                play("click")

        for title, rect in NAV_RECTS.items():
            if clicked(rect, event):
                self.popup = title
                play("click")

        if clicked(ENTER_RECT, event): self.saveName()

        if clicked(START_RECT, event):
            self.session.name = self.typedName.strip() or "Explorer"
            self.session.seed = random.randint(1, 9999)
            play("start")
            self.goTo(self.session.mode)


    def drawToggle(self, rect, title, subtitle, selected, titleSize):
        if selected: box(self.window, rect, (42, 34, 48), GOLD, GOLD_DARK, 12, 4)
        else: box(self.window, rect, CARD, CARD_EDGE, SHADOW, 12, 4)
        text(self.window, title, "pixel", titleSize, TEXT, rect.centerx, rect.centery - 11, True)
        text(self.window, subtitle, "body", 13, LIGHT, rect.centerx, rect.centery + 14, True)


    def drawNav(self, rect, words):
        pygame.draw.rect(self.window, (40, 33, 56) if isHover(rect) else (24, 20, 34), rect, border_radius=10)
        pygame.draw.rect(self.window, CARD_EDGE, rect, 2, border_radius=10)
        text(self.window, words, "pixel", 14, TEXT, rect.centerx, rect.centery, True)


    def drawTitle(self, words, y):
        for color, shift in [(INK, 12), (GOLD_DARK, 6), (GOLD, 0)]:
            self.window.blit(font("title", 52).render(words, True, color), (33, y + shift))


    def drawIntro(self):
        x = 33
        for letter in "A LOGIC CAVE CRAWLER": x = text(self.window, letter, "body", 13, MUTED, x, 66).right + 3
        self.drawTitle("WUMPUS", 100)
        self.drawTitle("WORLD", 160)
        text(self.window, "Find the gold. Read the breeze and the stench. Climb", "body", 17, (214, 204, 232), 33, 245)
        text(self.window, "out before the cave eats you.", "body", 17, (214, 204, 232), 33, 269)
        for title, rect in NAV_RECTS.items(): self.drawNav(rect, title)


    def drawCard(self):
        window = self.window
        box(window, SETUP_CARD, PANEL, CARD_EDGE, SHADOW, 18, 8)
        window.blit(font("title", 13).render("NEW EXPEDITION", True, TEXT), (786, 90))

        text(window, "MODE", "pixel", 13, MUTED, 786, 120)
        self.drawToggle(MODE_RECTS["human"], "You play", "Keyboard or mouse", self.session.mode == "human", 18)
        self.drawToggle(MODE_RECTS["agent"], "AI agent", "Watch it reason", self.session.mode == "agent", 18)

        text(window, "CAVE SIZE", "pixel", 13, MUTED, 786, 236)
        for size, rect in SIZE_RECTS.items():
            self.drawToggle(rect, str(size) + "x" + str(size), SIZE_NAMES[size], self.session.size == size, 22)

        wumpusText, pitText = HAZARDS[self.session.size]
        pygame.draw.rect(window, CARD, (786, 341, 388, 42), border_radius=10)
        window.blit(image("wumpus", 24), (798, 350))
        text(window, wumpusText, "pixel", 14, TEXT, 828, 353)
        window.blit(image("pit", 24), (920, 350))
        text(window, pitText, "pixel", 14, TEXT, 950, 353)
        pygame.draw.rect(window, (36, 48, 74), (1044, 351, 118, 22), border_radius=6)
        text(window, "ALWAYS SOLVABLE", "pixel", 11, SAFE_LIGHT, 1103, 362, True)

        text(window, "Enter Name", "pixel", 13, MUTED, 786, 401)
        pygame.draw.rect(window, BG, NAME_BOX, border_radius=10)
        pygame.draw.rect(window, CARD_EDGE, NAME_BOX, 2, border_radius=10)
        cursor = "|" if (pygame.time.get_ticks() // 500) % 2 == 0 else ""
        text(window, self.typedName + cursor, "pixel", 18, TEXT, NAME_BOX.x + 14, NAME_BOX.y + 13)
        button(window, ENTER_RECT, "Enter", "dark", 15)
        button(window, START_RECT, "START", "gold", 20, "icon_play")


    def drawPopup(self):
        window = self.window
        shade(window, 200)
        popup = pygame.Rect(240, 140, 800, 440)
        box(window, popup, PANEL, CARD_EDGE, SHADOW, 18, 8)
        window.blit(font("title", 13).render(self.popup.upper(), True, GOLD), (popup.x + 32, popup.y + 32))

        if self.popup == "Tileset":
            for i, picture in enumerate(TILESET):
                x = popup.x + 40 + i * 104
                pygame.draw.rect(window, CARD, (x, popup.y + 110, 80, 80), border_radius=8)
                window.blit(image(picture, 64), (x + 8, popup.y + 118))
                text(window, picture, "body", 14, MUTED, x + 40, popup.y + 210, True)
        else:
            for i, line in enumerate(POPUPS[self.popup]):
                text(window, line, "body", 18, TEXT, popup.x + 32, popup.y + 90 + i * 46)

        text(window, "Click anywhere or press ESC to close", "pixel", 14, DIM, popup.centerx, popup.bottom - 30, True)


    def draw(self):
        self.window.blit(self.scene, (0, 0))
        self.drawIntro()
        self.drawCard()
        if self.message: text(self.window, self.message, "pixel", 15, GOLD, SETUP_CARD.centerx, SETUP_CARD.bottom + 32, True)
        if self.popup: self.drawPopup()


if __name__ == "__main__":
    window, clock = startWindow("Wumpus World - Menu")
    print("Next screen:", MenuScreen(window, clock, Session()).run())
    pygame.quit()

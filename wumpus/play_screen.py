import pygame
from wumpus.assets import font, play, toggleSound
from wumpus.config import *
from wumpus.map_view import drawMap, mapSize
from wumpus.screen import Screen
from wumpus.ui import text, textWidth, box, iconButton, soundIcon, shade, clicked, background
from wumpus.world import World, Player

SOUND_RECT = pygame.Rect(1108, 10, 44, 44)
PAUSE_RECT = pygame.Rect(1160, 10, 44, 44)
HOME_RECT = pygame.Rect(1212, 10, 44, 44)
END_DELAY = 90


def soundFor(action, player, message):
    if player.result == "dead": return "dead"
    if player.result == "win": return "win"
    if player.result == "left": return "climb"
    if player.scream: return "scream"
    if player.bump: return "bump"
    if action == "grab" and message.startswith("You grabbed"): return "gold"
    if action == "forward": return "step"
    if action == "shoot": return "shoot"
    return "turn"


class PlayScreen(Screen):

    def __init__(self, window, clock, session):
        super().__init__(window, clock, session)
        self.world = World(session.size, session.seed)
        self.player = Player()
        self.scene = background()
        self.paused = False
        self.endTimer = 0


    def doAction(self, action):
        message = self.world.act(self.player, action)
        play(soundFor(action, self.player, message))
        return message


    def handle(self, event):
        if clicked(SOUND_RECT, event): toggleSound()
        if clicked(PAUSE_RECT, event): self.paused = not self.paused
        if clicked(HOME_RECT, event): self.goTo("menu")

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE: self.goTo("menu")
            if event.key == pygame.K_m: toggleSound()


    def update(self):
        if not self.player.over: return
        self.endTimer += 1
        if self.endTimer > END_DELAY:
            self.session.world = self.world
            self.session.player = self.player
            self.goTo("end")


    def drawTopBar(self, label=""):
        window, player = self.window, self.player
        pygame.draw.rect(window, SHADOW, (0, 0, WIDTH, 68))
        pygame.draw.rect(window, PANEL, (0, 0, WIDTH, 64))
        pygame.draw.line(window, PANEL_EDGE, (0, 63), (WIDTH, 63), 2)
        if label: text(window, label, "pixel", 22, TEXT, 24, 18)

        x = 1090 - textWidth(player.actions, "pixel", 28)
        text(window, player.actions, "pixel", 28, TEXT, x, 14)
        x -= textWidth("ACTIONS", "pixel", 13) + 8
        text(window, "ACTIONS", "pixel", 13, MUTED, x, 28)
        x -= textWidth(player.score, "pixel", 28) + 22
        text(window, player.score, "pixel", 28, GOLD if player.score >= 0 else PINK, x, 14)
        x -= textWidth("SCORE", "pixel", 13) + 8
        text(window, "SCORE", "pixel", 13, MUTED, x, 28)

        iconButton(window, SOUND_RECT, soundIcon())
        iconButton(window, PAUSE_RECT, "icon_pause")
        iconButton(window, HOME_RECT, "icon_home")


    def drawMapCard(self, card, tile, view="player", agent=None, centred=True):
        box(self.window, card)
        size = mapSize(self.world.size, tile)
        left = card.centerx - size // 2
        top = card.y + 18 + (576 - size) // 2 if centred else card.y + 16
        pygame.draw.rect(self.window, SHADOW, (left - 3, top - 3, size + 6, size + 6), border_radius=6)
        drawMap(self.window, self.world, self.player, left, top, tile, view, agent)
        return top + size


    def drawPaused(self):
        if not self.paused: return
        shade(self.window)
        title = font("title", 32).render("PAUSED", True, GOLD)
        self.window.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
        text(self.window, "Press P or the pause button to continue", "pixel", 18, TEXT, WIDTH // 2, HEIGHT // 2 + 30, True)

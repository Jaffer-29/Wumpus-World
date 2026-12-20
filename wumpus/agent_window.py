import random
import pygame
from wumpus.agent import Agent
from wumpus.assets import image, font, startWindow
from wumpus.config import *
from wumpus.play_screen import PlayScreen
from wumpus.screen import Session
from wumpus.ui import text, textWidth, box, button, senseChip, clicked

SPEEDS = {1: 40, 2: 20, 4: 8}
SPEED_KEYS = {pygame.K_1: 1, pygame.K_2: 2, pygame.K_4: 4}
TAG_COLORS = {"PERCEPT": [(42, 34, 56), LIGHT],
              "SAFE": [(36, 48, 74), SAFE_LIGHT],
              "PROVEN": [(58, 36, 24), ORANGE],
              "SCREAM": [(60, 26, 34), PINK]
              }

MAP_CARD = pygame.Rect(24, 80, 492, 632)
PLAY_RECT = pygame.Rect(562, 542, 120, 48)
STEP_RECT = pygame.Rect(694, 542, 110, 48)
SPEED_RECTS = {1: pygame.Rect(1084, 546, 50, 40),
               2: pygame.Rect(1136, 546, 50, 40),
               4: pygame.Rect(1188, 546, 50, 40)
               }
LEGEND = [["Proven safe", SAFE], ["Proven danger", DANGER], ["Unknown", "fog"], ["Visited", "floor_a"]]


class AgentScreen(PlayScreen):

    def __init__(self, window, clock, session):
        super().__init__(window, clock, session)
        self.agent = Agent(session.size)
        self.agent.learn(self.player.square(), self.world.percepts(self.player))
        self.playing = False
        self.speed = 1
        self.timer = 0


    def step(self):
        if self.paused or self.player.over: return
        action = self.agent.nextAction(self.player, self.world.percepts(self.player))
        self.doAction(action)
        self.agent.learn(self.player.square(), self.world.percepts(self.player))


    def handle(self, event):
        super().handle(event)
        if clicked(PLAY_RECT, event): self.playing = not self.playing
        if clicked(STEP_RECT, event): self.step()
        for value, rect in SPEED_RECTS.items():
            if clicked(rect, event): self.speed = value

        if event.type != pygame.KEYDOWN: return
        if event.key == pygame.K_SPACE: self.step()
        if event.key == pygame.K_p: self.playing = not self.playing
        if event.key in SPEED_KEYS: self.speed = SPEED_KEYS[event.key]


    def update(self):
        super().update()
        if not self.playing or self.paused: return
        self.timer += 1
        if self.timer >= SPEEDS[self.speed]:
            self.timer = 0
            self.step()


    def drawLegend(self, y):
        x = 44
        for word, sample in LEGEND:
            if word.startswith("Proven"): pygame.draw.rect(self.window, sample, (x, y, 16, 16), 2, border_radius=3)
            else: self.window.blit(image(sample, 16), (x, y))
            x = text(self.window, word, "pixel", 14, LIGHT, x + 22, y).right + 22


    def drawStat(self, x, label, value, color):
        y = MAP_CARD.bottom - 84
        pygame.draw.rect(self.window, CARD, (x, y, 140, 64), border_radius=10)
        text(self.window, label, "pixel", 13, MUTED, x + 12, y + 10)
        text(self.window, value, "pixel", 22, color, x + 12, y + 30)


    def drawDecision(self):
        window, agent = self.window, self.agent
        box(window, pygame.Rect(540, 80, 716, 166), (18, 26, 46), SAFE)
        window.blit(font("title", 11).render("NEXT DECISION", True, SAFE_LIGHT), (562, 100))
        text(window, agent.decision, "pixel", 30, TEXT, 562, 120)
        text(window, agent.reason, "body", 15, LIGHT, 562, 168)

        x = 1236
        for action in reversed(list(agent.plan)[:3]):
            width = textWidth(ACTION_NAMES[action], "pixel", 14) + 20
            x -= width
            pygame.draw.rect(window, (31, 42, 68), (x, 202, width, 30), border_radius=6)
            text(window, ACTION_NAMES[action], "pixel", 14, TEXT, x + width // 2, 217, True)
            x -= 8


    def drawKnowledge(self):
        window = self.window
        box(window, pygame.Rect(540, 260, 716, 250))
        window.blit(font("title", 12).render("KNOWLEDGE BASE", True, TEXT), (562, 280))
        text(window, str(len(self.agent.facts)) + " facts", "pixel", 13, MUTED, 1180, 280)

        for i, (tag, words) in enumerate(self.agent.facts[-7:]):
            fill, color = TAG_COLORS[tag]
            y = 310 + i * 28
            pygame.draw.rect(window, fill, (562, y, 80, 22), border_radius=4)
            text(window, tag, "pixel", 12, color, 602, y + 11, True)
            text(window, words, "body", 15, TEXT, 656, y + 1)


    def drawControls(self):
        window = self.window
        box(window, pygame.Rect(540, 524, 716, 84))
        button(window, PLAY_RECT, "Pause" if self.playing else "Play", "blue", 16, "icon_pause" if self.playing else "icon_play")
        button(window, STEP_RECT, "Step", "dark", 16, "icon_step")
        text(window, "SPACE step   P play", "pixel", 13, DIM, 822, 559)

        text(window, "Speed", "pixel", 14, MUTED, 1032, 559)
        pygame.draw.rect(window, BG, (1080, 542, 162, 48), border_radius=10)
        for value, rect in SPEED_RECTS.items():
            if value == self.speed: pygame.draw.rect(window, CARD_EDGE, rect, border_radius=7)
            text(window, str(value) + "x", "pixel", 15, TEXT if value == self.speed else MUTED, rect.centerx, rect.centery, True)


    def drawSensors(self):
        percepts = self.world.percepts(self.player)
        box(self.window, pygame.Rect(540, 622, 716, 90))
        self.window.blit(font("title", 11).render("Sensor", True, TEXT), (562, 661))
        for i, sense in enumerate(SENSES):
            senseChip(self.window, pygame.Rect(660 + i * 116, 639, 106, 56), sense, percepts[sense[0]], True)


    def draw(self):
        self.window.blit(self.scene, (0, 0))
        self.drawTopBar("AI Agent")
        mapBottom = self.drawMapCard(MAP_CARD, AGENT_TILE[self.world.size], "agent", self.agent, False)
        self.drawLegend(mapBottom + 20)
        self.drawStat(44, "Safe squares", len(self.agent.safe), SAFE_LIGHT)
        self.drawStat(196, "Facts", len(self.agent.facts), TEXT)
        self.drawStat(348, "Explored", len(self.player.visited), TEXT)
        self.drawDecision()
        self.drawKnowledge()
        self.drawControls()
        self.drawSensors()
        self.drawPaused()


if __name__ == "__main__":
    window, clock = startWindow("Wumpus World - AI Agent")
    session = Session()
    session.mode = "agent"
    session.seed = random.randint(1, 9999)
    print("Next screen:", AgentScreen(window, clock, session).run())
    pygame.quit()

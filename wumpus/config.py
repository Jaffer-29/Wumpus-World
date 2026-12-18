WIDTH = 1280
HEIGHT = 720
FPS = 60

BG = (14, 11, 20)
PANEL = (21, 17, 31)
PANEL_EDGE = (42, 34, 56)
SHADOW = (10, 8, 16)
CARD = (31, 26, 44)
CARD_EDGE = (58, 49, 80)
TEXT = (237, 230, 247)
LIGHT = (201, 191, 224)
MUTED = (168, 155, 194)
DIM = (138, 127, 168)
INK = (27, 20, 36)
GOLD = (255, 211, 77)
GOLD_DARK = (154, 90, 24)
PINK = (255, 138, 142)
RED = (229, 72, 77)
RED_DARK = (110, 31, 37)
ORANGE = (255, 178, 125)
DANGER = (255, 138, 61)
SAFE = (90, 176, 255)
SAFE_LIGHT = (159, 208, 255)
BREEZE = (143, 227, 240)
STENCH = (166, 214, 90)

DIRECTIONS = ["up", "right", "down", "left"]
STEPS = {"up": (0, 1), "right": (1, 0), "down": (0, -1), "left": (-1, 0)}
DIRECTION_OF_STEP = {step: direction for direction, step in STEPS.items()}
DIRECTION_NAMES = {"up": "North", "right": "East", "down": "South", "left": "West"}
TURNS = {0: [], 1: ["right"], 2: ["right", "right"], 3: ["left"]}

ACTION_NAMES = {"forward": "FORWARD", "left": "TURN LEFT", "right": "TURN RIGHT",
                "grab": "GRAB", "shoot": "SHOOT", "climb": "CLIMB"
                }

WUMPUS_COUNT = {4: 1, 6: 1, 8: 2}
PIT_COUNT = {4: 3, 6: 5, 8: 7}
START_ZONE = [(1, 1), (2, 1), (1, 2)]
GAME_TILE = {4: 96, 6: 80, 8: 64}
AGENT_TILE = {4: 80, 6: 64, 8: 48}

ACTION_COST = 1
ARROW_COST = 10
DEATH_COST = 1000
GOLD_REWARD = 1000

SENSES = [["stench", "STENCH", STENCH],
          ["breeze", "BREEZE", BREEZE],
          ["glitter", "GLITTER", GOLD],
          ["bump", "BUMP", DANGER],
          ["scream", "SCREAM", PINK]
          ]

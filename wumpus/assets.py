import os
import pygame
from wumpus.config import WIDTH, HEIGHT

ROOT = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))
FOLDER = os.path.join(ROOT, "resources")
FONT_FILES = {"title": "PressStart2P-Regular.ttf", "pixel": "PixelifySans.ttf"}

images = {}
fonts = {}
sounds = {}
settings = {"sound": True}


def startWindow(title):
    pygame.init()
    window = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.RESIZABLE)
    pygame.display.set_caption(title)
    pygame.display.set_icon(pygame.image.load(os.path.join(FOLDER, "images", "wumpus.png")))
    loadSounds()
    return window, pygame.time.Clock()


def image(name, size, alpha=255):
    key = (name, size, alpha)
    if key not in images:
        picture = pygame.image.load(os.path.join(FOLDER, "images", name + ".png")).convert_alpha()
        picture = pygame.transform.scale(picture, (size, size))
        if alpha < 255: picture.set_alpha(alpha)
        images[key] = picture
    return images[key]


def font(kind, size):
    key = (kind, size)
    if key not in fonts:
        path = os.path.join(FOLDER, "fonts", FONT_FILES.get(kind, ""))
        if kind in FONT_FILES and os.path.exists(path): fonts[key] = pygame.font.Font(path, size)
        elif kind == "body": fonts[key] = pygame.font.SysFont("segoeui,arial,helvetica", size)
        else: fonts[key] = pygame.font.SysFont("consolas,couriernew", size, True)
    return fonts[key]


def loadSounds():
    try:
        pygame.mixer.init()
    except pygame.error:
        return

    folder = os.path.join(FOLDER, "sounds")
    for file in os.listdir(folder):
        if file.endswith(".wav"):
            sounds[file[:-4]] = pygame.mixer.Sound(os.path.join(folder, file))
            sounds[file[:-4]].set_volume(0.6)


def play(name):
    if settings["sound"] and name in sounds: sounds[name].play()


def toggleSound():
    settings["sound"] = not settings["sound"]

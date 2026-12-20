import pygame
from wumpus.assets import image, font, settings
from wumpus.config import *


def text(window, words, kind, size, color, x, y, center=False):
    picture = font(kind, size).render(str(words), True, color)
    rect = picture.get_rect(center=(x, y)) if center else picture.get_rect(topleft=(x, y))
    window.blit(picture, rect)
    return rect


def textWidth(words, kind, size): return font(kind, size).size(str(words))[0]


def isHover(rect): return rect.collidepoint(pygame.mouse.get_pos())


def clicked(rect, event):
    return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and rect.collidepoint(event.pos)


def lighter(color, amount=18): return tuple(min(c + amount, 255) for c in color)


def box(window, rect, fill=PANEL, edge=PANEL_EDGE, shadow=SHADOW, radius=16, drop=6):
    pygame.draw.rect(window, shadow, rect.move(0, drop), border_radius=radius)
    pygame.draw.rect(window, fill, rect, border_radius=radius)
    pygame.draw.rect(window, edge, rect, 2, border_radius=radius)


def seeThrough(window, rect, color, alpha, radius=0):
    layer = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(layer, color + (alpha,), layer.get_rect(), border_radius=radius)
    window.blit(layer, rect.topleft)


def shade(window, alpha=190):
    layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    layer.fill((8, 6, 12, alpha))
    window.blit(layer, (0, 0))


BUTTON_STYLES = {"gold": (GOLD, (255, 242, 168), GOLD_DARK, INK),
                 "pink": (PINK, PINK, RED_DARK, INK),
                 "blue": (SAFE, SAFE_LIGHT, (42, 92, 148), BG),
                 "dark": (CARD, CARD_EDGE, SHADOW, TEXT)
                 }


def button(window, rect, words, style="dark", size=16, icon=None):
    fill, edge, shadow, color = BUTTON_STYLES[style]
    box(window, rect, lighter(fill) if isHover(rect) else fill, edge, shadow, 12, 5)

    if icon is None:
        text(window, words, "pixel", size, color, rect.centerx, rect.centery, True)
        return
    width = textWidth(words, "pixel", size) + 26
    left = rect.centerx - width // 2
    window.blit(image(icon, 18), (left, rect.centery - 9))
    text(window, words, "pixel", size, color, left + 26, rect.centery - font("pixel", size).get_height() // 2)


def iconButton(window, rect, icon):
    box(window, rect, lighter(CARD) if isHover(rect) else CARD, (46, 38, 64), SHADOW, 10, 3)
    window.blit(image(icon, 24), (rect.centerx - 12, rect.centery - 12))


def soundIcon(): return "icon_sound_on" if settings["sound"] else "icon_sound_off"


def chip(window, x, y, words, fill, color, size=12):
    width = textWidth(words, "pixel", size) + 16
    pygame.draw.rect(window, fill, (x, y, width, 22), border_radius=6)
    text(window, words, "pixel", size, color, x + width // 2, y + 11, True)
    return width


def background():
    picture = pygame.Surface((WIDTH, HEIGHT))
    picture.fill(BG)
    glow = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for i in range(24):
        rect = pygame.Rect(0, 0, 1300 - i * 45, 900 - i * 32)
        rect.center = (380, 290)
        pygame.draw.ellipse(glow, (40, 30, 62, 6), rect)
    picture.blit(glow, (0, 0))
    return picture


def senseChip(window, rect, sense, active, small=False):
    key, word, color = sense
    if active:
        if not small: seeThrough(window, rect.inflate(16, 16), color, 26, 18)
        pygame.draw.rect(window, (31, 30, 38), rect, border_radius=12)
        seeThrough(window, rect, color, 34, 12)
        pygame.draw.rect(window, color, rect, 2, border_radius=12)
    else:
        pygame.draw.rect(window, (26, 21, 36), rect, border_radius=12)
        pygame.draw.rect(window, PANEL_EDGE, rect, 2, border_radius=12)

    alpha = 255 if active else 70
    if small:
        window.blit(image("icon_" + key, 28, alpha), (rect.x + 8, rect.y + 14))
        text(window, word, "pixel", 13, color if active else DIM, rect.x + 40, rect.y + 20)
    else:
        window.blit(image("icon_" + key, 40, alpha), (rect.centerx - 20, rect.y + 14))
        text(window, word, "pixel", 15, color if active else DIM, rect.centerx, rect.y + 72, True)

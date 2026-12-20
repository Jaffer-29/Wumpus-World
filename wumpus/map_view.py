import pygame
from wumpus.assets import image
from wumpus.config import BG, GOLD, SAFE, SAFE_LIGHT, DANGER
from wumpus.search import neighbours
from wumpus.ui import text, seeThrough

LABEL = (200, 190, 220)


def mapSize(size, tile): return size * tile + tile


def drawWalls(window, size, left, top, tile):
    half = tile // 2
    total = mapSize(size, tile)
    wall = image("wall", tile)

    for i in range(size + 2):
        for j in range(size + 2):
            if 0 < i < size + 1 and 0 < j < size + 1: continue
            x = left if i == 0 else left + half + (i - 1) * tile
            y = top if j == 0 else top + half + (j - 1) * tile
            w = half if i in (0, size + 1) else tile
            h = half if j in (0, size + 1) else tile
            window.blit(wall, (x, y), pygame.Rect(0, 0, w, h))

    seeThrough(window, pygame.Rect(left, top, total, total), BG, 70)

    for i in range(1, size + 1):
        centre = left + half + (i - 1) * tile + half
        if i % 2 == 1:
            seeThrough(window, pygame.Rect(centre - half, top, tile, half), (255, 170, 70), 45)
            window.blit(image("torch", half), (centre - half // 2, top))
        text(window, i, "pixel", max(10, tile // 4), LABEL, centre, top + total - half // 2, True)
        text(window, i, "pixel", max(10, tile // 4), LABEL, left + half // 2, top + half + (size - i) * tile + half, True)


def arrowPoints(direction, x, y, tile):
    cx, cy = x + tile // 2, y + tile // 2
    s = max(5, tile // 12)
    t = tile // 2 - 4
    if direction == "up": return [(cx - s, cy - t + s), (cx + s, cy - t + s), (cx, cy - t)]
    if direction == "down": return [(cx - s, cy + t - s), (cx + s, cy + t - s), (cx, cy + t)]
    if direction == "right": return [(cx + t - s, cy - s), (cx + t - s, cy + s), (cx + t, cy)]
    return [(cx - t + s, cy - s), (cx - t + s, cy + s), (cx - t, cy)]


def drawHero(window, player, x, y, tile):
    pygame.draw.ellipse(window, (0, 0, 0), (x + tile // 5, y + tile - tile // 6, tile * 3 // 5, tile // 9))
    window.blit(image("hero_left" if player.direction == "left" else "hero_right", tile), (x, y))
    pygame.draw.polygon(window, GOLD, arrowPoints(player.direction, x, y, tile))


def drawBadges(window, world, square, x, y, tile):
    around = neighbours(square, world.size)
    badges = []
    if any(n in world.pits for n in around): badges.append("icon_breeze")
    if any(n in world.wumpus for n in around): badges.append("icon_stench")
    if world.gold == square: badges.append("icon_glitter")

    size = tile * 3 // 10
    for i, badge in enumerate(badges):
        bx = x + tile // 20 + i * (size + 3)
        by = y + tile - size - tile // 20
        pygame.draw.rect(window, BG, (bx, by, size, size), border_radius=4)
        window.blit(image(badge, size - 4), (bx + 2, by + 2))


def drawKnown(window, agent, square, x, y, tile):
    rect = pygame.Rect(x, y, tile, tile)
    if square in agent.pits or square in agent.wumpus:
        window.blit(image("fog", tile), (x, y))
        seeThrough(window, rect, DANGER, 50)
        pygame.draw.rect(window, DANGER, rect, 3)
        window.blit(image("pit" if square in agent.pits else "wumpus", tile * 2 // 3), (x + tile // 6, y + tile // 6))
        return True
    if square in agent.safe:
        seeThrough(window, rect, (8, 10, 22), 115)
        seeThrough(window, rect, SAFE, 30)
        pygame.draw.rect(window, SAFE, rect, 3)
        text(window, "SAFE", "pixel", max(10, tile // 6), SAFE_LIGHT, x + tile // 2, y + tile // 2, True)
        return True
    return False


def drawMap(window, world, player, left, top, tile, view="player", agent=None):
    size = world.size
    half = tile // 2
    reveal = view == "reveal" or player.result == "dead"
    drawWalls(window, size, left, top, tile)

    frontier = set()
    for square in player.visited: frontier.update(neighbours(square, size))
    frontier -= player.visited

    for x in range(1, size + 1):
        for y in range(1, size + 1):
            square = (x, y)
            px = left + half + (x - 1) * tile
            py = top + half + (size - y) * tile
            window.blit(image("floor_b" if (x * 7 + y * 3) % 3 == 0 else "floor_a", tile), (px, py))

            if not reveal and square not in player.visited:
                if agent is not None and drawKnown(window, agent, square, px, py, tile): continue
                if square in frontier:
                    window.blit(image("fog", tile, 184), (px, py))
                    text(window, "?", "pixel", tile * 2 // 5, (179, 168, 209), px + half, py + half, True)
                else:
                    window.blit(image("fog", tile), (px, py))
                continue

            if square == (1, 1): window.blit(image("ladder", tile), (px, py))
            if square in world.pits: window.blit(image("pit", tile), (px, py))
            if square in world.wumpus or square in world.deadWumpus: window.blit(image("wumpus", tile), (px, py))
            if square in world.deadWumpus: window.blit(image("skull", half), (px + half, py))
            if world.gold == square:
                window.blit(image("glow", tile), (px, py))
                window.blit(image("gold", tile), (px, py))
            if square == player.square() and player.result != "dead": drawHero(window, player, px, py, tile)
            drawBadges(window, world, square, px, py, tile)

    if not reveal:
        px = left + half + (player.x - 1) * tile
        py = top + half + (size - player.y) * tile
        window.blit(image("glow", tile * 4), (px - tile * 3 // 2, py - tile * 3 // 2))

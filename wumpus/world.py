import random
from wumpus.config import DIRECTIONS, STEPS, DIRECTION_NAMES, WUMPUS_COUNT, PIT_COUNT, START_ZONE, ACTION_COST, ARROW_COST, DEATH_COST, GOLD_REWARD
from wumpus.search import neighbours, findPath


def name(square): return "(" + str(square[0]) + "," + str(square[1]) + ")"


def describe(percepts):
    feelings = []
    if percepts["stench"]: feelings.append("you smell a stench")
    if percepts["breeze"]: feelings.append("you feel a breeze")
    if percepts["glitter"]: feelings.append("something glitters")

    if not feelings: return "Nothing here. The air is still."
    sentence = ", ".join(feelings[:-1]) + " and " + feelings[-1] + "." if len(feelings) > 1 else feelings[0] + "."
    return sentence[0].upper() + sentence[1:]


class Player:

    def __init__(self):
        self.x, self.y = 1, 1
        self.direction = "right"
        self.arrows = 1
        self.hasGold = False
        self.score = 0
        self.actions = 0
        self.visited = {(1, 1)}
        self.bump = False
        self.scream = False
        self.over = False
        self.result = ""
        self.cause = ""


    def square(self): return (self.x, self.y)


    def turn(self, change):
        index = DIRECTIONS.index(self.direction)
        self.direction = DIRECTIONS[(index + change) % 4]
        return "Turned to face " + DIRECTION_NAMES[self.direction] + "."


    def end(self, result, cause, points):
        self.over = True
        self.result = result
        self.cause = cause
        self.score += points


class World:

    def __init__(self, size, seed):
        self.size = size
        self.deadWumpus = set()
        random.seed(seed)

        squares = []
        for x in range(1, size + 1):
            for y in range(1, size + 1):
                if (x, y) not in START_ZONE: squares.append((x, y))

        while True:
            hazards = set()
            self.pits = self.place(squares, PIT_COUNT[size], hazards)
            self.wumpus = self.place(squares, WUMPUS_COUNT[size], hazards)
            if self.pits is None or self.wumpus is None: continue

            free = []
            for square in squares:
                if square not in hazards: free.append(square)
            self.gold = random.choice(free)

            walkable = set(free) | set(START_ZONE)
            if findPath((1, 1), self.gold, walkable, size) is not None: return


    def place(self, squares, count, hazards):
        choices = squares[:]
        random.shuffle(choices)
        placed = set()

        for square in choices:
            if len(placed) == count: break
            if square in hazards: continue

            touching = False
            for neighbor in neighbours(square, self.size):
                if neighbor in hazards: touching = True
            if touching: continue

            placed.add(square)
            hazards.add(square)

        if len(placed) < count: return None
        return placed


    def inside(self, square): return 1 <= square[0] <= self.size and 1 <= square[1] <= self.size


    def percepts(self, player):
        percepts = {"stench": False, "breeze": False, "glitter": self.gold == player.square(),
                    "bump": player.bump, "scream": player.scream}

        for neighbor in neighbours(player.square(), self.size):
            if neighbor in self.pits: percepts["breeze"] = True
            if neighbor in self.wumpus: percepts["stench"] = True
        return percepts


    def act(self, player, action):
        player.bump = False
        player.scream = False
        player.actions += 1
        player.score -= ACTION_COST

        if action == "left": return player.turn(-1)
        if action == "right": return player.turn(1)
        if action == "forward": return self.forward(player)
        if action == "grab": return self.grab(player)
        if action == "shoot": return self.shoot(player)
        return self.climb(player)


    def forward(self, player):
        dx, dy = STEPS[player.direction]
        square = (player.x + dx, player.y + dy)

        if not self.inside(square):
            player.bump = True
            return "Bump! A wall blocks the way."

        player.x, player.y = square
        player.visited.add(square)

        if square in self.pits:
            player.end("dead", "Pit", -DEATH_COST)
            return "You fell into a pit at " + name(square) + "."

        if square in self.wumpus:
            player.end("dead", "Wumpus", -DEATH_COST)
            return "The Wumpus ate you at " + name(square) + "."

        if square == (1, 1) and player.hasGold:
            player.end("win", "", GOLD_REWARD)
            return "You made it back to (1,1) with the gold!"

        return "Moved to " + name(square) + ". " + describe(self.percepts(player))


    def grab(self, player):
        if self.gold != player.square(): return "There is nothing to grab here."
        self.gold = None
        player.hasGold = True
        return "You grabbed the gold! Now get back to (1,1)."


    def shoot(self, player):
        if player.arrows == 0: return "You have no arrows left."
        player.arrows = 0
        player.score -= ARROW_COST
        dx, dy = STEPS[player.direction]
        square = (player.x + dx, player.y + dy)

        while self.inside(square):
            if square in self.wumpus:
                self.wumpus.remove(square)
                self.deadWumpus.add(square)
                player.scream = True
                return "You shot an arrow... a terrible scream!"
            square = (square[0] + dx, square[1] + dy)

        return "You shot an arrow. It hit a wall."


    def climb(self, player):
        if player.square() != (1, 1): return "You can only climb out at (1,1)."
        player.end("left", "", 0)
        return "You climbed out without the gold."

from collections import deque
from wumpus.config import DIRECTIONS, DIRECTION_OF_STEP, STEPS, TURNS, WUMPUS_COUNT
from wumpus.search import neighbours, findPath
from wumpus.world import name


class Agent:

    def __init__(self, size):
        self.size = size
        self.visited = {}
        self.noPit = set()
        self.noWumpus = set()
        self.safe = set()
        self.pits = set()
        self.wumpus = set()
        self.wumpusLeft = WUMPUS_COUNT[size]
        self.target = None
        self.plan = deque()
        self.facts = []
        self.decision = "Look around"
        self.reason = "Starting at (1,1)."


    def nextAction(self, player, percepts):
        self.learn(player.square(), percepts)
        if not self.plan: self.plan = deque(self.think(player))
        return self.plan.popleft()


    def learn(self, square, percepts):
        if percepts["scream"] and self.target is not None: self.heardScream()
        if square in self.visited: return

        self.visited[square] = percepts
        self.addFact("PERCEPT", name(square) + ": " + self.feelings(percepts))

        self.noPit.add(square)
        self.noWumpus.add(square)
        if not percepts["breeze"]: self.noPit.update(neighbours(square, self.size))
        if not percepts["stench"]: self.noWumpus.update(neighbours(square, self.size))

        self.findDangers()
        self.updateSafe()


    def findDangers(self):
        for square, percepts in self.visited.items():
            if percepts["breeze"]:
                suspects = self.suspects(square, self.noPit)
                if len(suspects) == 1 and suspects[0] not in self.pits:
                    self.pits.add(suspects[0])
                    self.addFact("PROVEN", "Pit at " + name(suspects[0]))

            if percepts["stench"] and self.wumpusLeft > 0:
                suspects = self.suspects(square, self.noWumpus)
                if len(suspects) == 1 and suspects[0] not in self.wumpus:
                    self.wumpus.add(suspects[0])
                    self.addFact("PROVEN", "Wumpus at " + name(suspects[0]))


    def suspects(self, square, cleared):
        result = []
        for neighbor in neighbours(square, self.size):
            if neighbor not in cleared: result.append(neighbor)
        return result


    def updateSafe(self):
        for square in self.noPit & self.noWumpus:
            if square in self.safe: continue
            self.safe.add(square)
            if square not in self.visited: self.addFact("SAFE", name(square) + " is safe")


    def heardScream(self):
        self.addFact("SCREAM", "Wumpus at " + name(self.target) + " is dead")
        self.wumpus.discard(self.target)
        self.noWumpus.add(self.target)
        self.wumpusLeft -= 1
        self.target = None

        if self.wumpusLeft == 0:
            for x in range(1, self.size + 1):
                for y in range(1, self.size + 1): self.noWumpus.add((x, y))
        self.updateSafe()


    def think(self, player):
        here = player.square()

        if self.visited[here]["glitter"] and not player.hasGold:
            return self.decide("Grab the gold", "Glitter at " + name(here) + ". The gold is right here.", ["grab"])

        if player.hasGold:
            path = findPath(here, (1, 1), self.safe, self.size)
            actions, facing = self.walk(path, player.direction)
            return self.decide("Go home", "Gold in hand. Walk back through safe squares to (1,1).", actions)

        plan = self.planExplore(here, player)
        if plan is None: plan = self.planShot(here, player)
        if plan is not None: return plan

        path = findPath(here, (1, 1), self.safe, self.size)
        actions, facing = self.walk(path, player.direction)
        return self.decide("Give up and climb", "No safe square is left to explore. Go back and climb out.", actions + ["climb"])


    def planExplore(self, here, player):
        best = None
        for square in self.safe:
            if square in self.visited: continue
            path = findPath(here, square, self.safe, self.size)
            if path is None: continue
            if best is None or len(path) < len(best): best = path

        if best is None: return None
        actions, facing = self.walk(best, player.direction)
        return self.decide("Move to " + name(best[-1]), name(best[-1]) + " is proven free of pits and the Wumpus.", actions)


    def planShot(self, here, player):
        if player.arrows == 0: return None

        for target in self.wumpus:
            for spot in self.visited:
                aim = self.lineOfFire(spot, target)
                if aim is None: continue
                path = findPath(here, spot, self.safe, self.size)
                if path is None: continue

                self.target = target
                actions, facing = self.walk(path, player.direction)
                reason = "Wumpus proven at " + name(target) + ". Stand at " + name(spot) + " and fire."
                return self.decide("Shoot the Wumpus", reason, actions + self.turnTo(facing, aim) + ["shoot"])

        return None


    def lineOfFire(self, spot, target):
        for direction in STEPS:
            dx, dy = STEPS[direction]
            x, y = spot[0] + dx, spot[1] + dy
            while 1 <= x <= self.size and 1 <= y <= self.size:
                if (x, y) == target: return direction
                if (x, y) not in self.safe: break
                x, y = x + dx, y + dy
        return None


    def walk(self, path, direction):
        actions = []
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            wanted = DIRECTION_OF_STEP[(b[0] - a[0], b[1] - a[1])]
            actions += self.turnTo(direction, wanted)
            actions.append("forward")
            direction = wanted
        return actions, direction


    def turnTo(self, direction, wanted):
        turns = (DIRECTIONS.index(wanted) - DIRECTIONS.index(direction)) % 4
        return TURNS[turns]


    def decide(self, decision, reason, actions):
        self.decision = decision
        self.reason = reason
        return actions


    def feelings(self, percepts):
        found = []
        for word in ["breeze", "stench", "glitter"]:
            if percepts[word]: found.append(word)
        if not found: return "nothing"
        return ", ".join(found)


    def addFact(self, tag, text):
        if [tag, text] not in self.facts: self.facts.append([tag, text])

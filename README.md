# Wumpus World

A 2D Python implementation of the classic Wumpus World game, built with pygame-ce. You can play it yourself, or watch an AI agent explore the cave using logical reasoning.

> **Status:** In development. The UI prototype is done. The core game logic and the AI agent are in progress.

## Features

Planned:

- **Human mode:** explore a hidden cave with fog of war and only the percepts you feel.
- **AI agent mode:** a reasoning agent that works out which squares are safe, dangerous or unknown, with a live reasoning panel.
- **Random hidden maps:** 4x4, 6x6 and 8x8 caves, with a solvability check so the gold is always reachable.
- **Seeds:** replay the same cave by entering a seed.
- **Full rules:** pits, the Wumpus, one arrow, gold, walls, and scoring.
- **Evaluation:** run the agent over many seeds to measure win rate and score.
- **Polish:** pixel-art style, animations, sound effects and a responsive window.

## How the game works

You enter a dark cave at the bottom-left square. Somewhere inside are a pit-filled maze, a deadly Wumpus and a pile of gold. You cannot see the map, only what you feel on your current square:

- **Breeze:** a pit is in an adjacent square.
- **Stench:** the Wumpus is in an adjacent square.
- **Glitter:** the gold is on your square.
- **Bump:** you walked into a wall.
- **Scream:** your arrow killed the Wumpus.

Grab the gold and climb out at the start square to win. Falling into a pit or walking into the Wumpus ends the game. The exact scoring and coordinate rules are written in `docs/conventions.md`.

## Screenshots

_Coming soon._

## Getting started

Requirements: Python 3.12 or newer and `pygame-ce`.

```
pip install -r requirements.txt
python src/ui/wumpus_ui.py
```

Run the command from the project root folder. If you add the optional pixel font, place `PressStart2P-Regular.ttf` in `assets/fonts/`.

## Project structure

```
wumpus-world/
  src/
    world/      core rules, map generation, percepts, scoring
    agent/      the AI agent and its reasoning
    ui/         pygame screens (menu, human mode, agent mode)
  tests/        tests for the rules and the agent
  assets/       fonts, images and sounds
  docs/         proposal, conventions and screenshots
  requirements.txt
  README.md
```

The game is built in three separate layers: the world and rules (no graphics), the agent (sees only percepts, never the hidden map), and the UI (only draws the state and reads input).

## Roadmap

- [x] Project proposal
- [x] UI prototype (menu, human mode, agent mode)
- [ ] Conventions note (coordinates, facing, percepts, scoring)
- [ ] World and rules engine with tests
- [ ] Map generator with solvability check
- [ ] Connect the UI to the real game (human mode)
- [ ] AI agent reasoning
- [ ] Connect the UI to the agent and its reasoning panel
- [ ] Game-over and win screens
- [ ] Art, animation and sound
- [ ] Evaluation across many seeds

## Credits

Art, fonts and sound effects will be listed here with their sources and licences.

## Author

M. Jaffer. GitHub: [Jaffer-29](https://github.com/Jaffer-29)

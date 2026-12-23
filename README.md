<h1 align="center">Wumpus World</h1>

<p align="center">
  A 2D pixel-art take on the classic AI puzzle, built in Python with pygame-ce.<br>
  Explore a hidden cave yourself, or watch an AI agent reason its way to the gold.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.12%2B-3776AB" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/pygame--ce-2D%20game-5AB0FF" alt="pygame-ce">
  <img src="https://img.shields.io/badge/status-complete-7EE092" alt="Status: complete">
  <img src="https://img.shields.io/badge/type-semester%20project-FFD34D" alt="Semester project">
</p>

<p align="center">
  <img src="docs/screenshots/Menu.png" alt="Wumpus World main menu" width="800">
</p>

## Contents

- [About this project](#about-this-project)
- [Features](#features)
- [How the game works](#how-the-game-works)
- [How the AI agent thinks](#how-the-ai-agent-thinks)
- [Screenshots](#screenshots)
- [Getting started](#getting-started)
- [Project structure](#project-structure)
- [Roadmap](#roadmap)
- [Inspiration and credits](#inspiration-and-credits)
- [Author](#author)

## About this project

This is my semester project. It turns a classic artificial intelligence problem into a game you can actually play: an explorer who can't see the map has to work out where danger is from small clues, and decide where it is safe to step next.

I wanted it to feel like a real indie game, not only a classroom demo. The look and feel are inspired by the pixel-art games shared on [itch.io](https://itch.io/) and by the clean, readable game icons of [Kenney's Game Icons](https://kenney.nl/assets/game-icons).

## Features

- **Human mode:** explore a hidden cave with fog of war, using only the percepts you feel.
- **AI agent mode:** a reasoning agent that works out which squares are safe, dangerous or unknown, with a live reasoning panel that explains each decision.
- **Random hidden maps:** 4x4, 6x6 and 8x8 caves, with a solvability check so the gold can always be reached.
- **Seeds:** replay the same cave by entering its seed.
- **Full rules:** pits, the Wumpus, one arrow, gold, walls and scoring.
- **Evaluation:** run the agent over many seeds to measure its win rate and score.
- **Polish:** pixel-art style, animations, sound effects and a resizable window.

## How the game works

You enter a dark cave at the bottom-left square. Somewhere inside are bottomless pits, a deadly Wumpus and a pile of gold. You can't see the map, only what you sense on your current square:

| Percept | Meaning |
|---------|---------|
| **Breeze** | A pit is in a neighbouring square. |
| **Stench** | The Wumpus is in a neighbouring square. |
| **Glitter** | The gold is on your square. |
| **Bump** | You walked into a wall. |
| **Scream** | Your arrow killed the Wumpus. |

Grab the gold and climb out at the start square to win. Falling into a pit or walking into the Wumpus ends the game. The exact scoring and coordinate rules are written in [`docs/conventions.md`](docs/conventions.md).

## How the AI agent thinks

The agent plays by the same rules as a human. It only ever sees percepts, never the hidden map.

1. **Sense:** on each new square it records what it feels.
2. **Clear squares:** no breeze means none of the neighbouring squares has a pit, and no stench means none has the Wumpus.
3. **Find danger:** when a breeze or stench can only come from one square, that square must be dangerous.
4. **Decide:** it moves to squares it has shown to be safe, and the reasoning panel explains every choice as it happens.

This is the classic knowledge-based agent from AI textbooks, turned into something you can watch step by step.

## Screenshots

| Main menu | Human mode |
|-----------|------------|
| ![Main menu](docs/screenshots/Menu.png) | ![Human mode](docs/screenshots/Human%20Mode.png) |

## Getting started

You need **Python 3.12 or newer**.

```bash
git clone https://github.com/Jaffer-29/Wumpus-World.git
cd Wumpus-World
pip install -r requirements.txt
python src/ui/wumpus_ui.py
```

Run the last command from the project's root folder. If you add the optional pixel font, place `PressStart2P-Regular.ttf` in `assets/fonts/`.

## Project structure

```
Wumpus-World/
├── src/
│   ├── world/      core rules, map generation, percepts and scoring
│   ├── agent/      the AI agent and its reasoning
│   └── ui/         pygame screens: menu, human mode, agent mode
├── tests/          tests for the rules and the agent
├── assets/         fonts, images and sounds
├── docs/           proposal, conventions and screenshots
├── requirements.txt
└── README.md
```

The game is built in three separate layers:

1. **World:** the rules and the hidden map, with no graphics.
2. **Agent:** sees only percepts, never the hidden map, exactly like a human player.
3. **UI:** only draws the current state and reads input.

Keeping them apart means the agent can't cheat, and the rules can be tested without opening a window.

## Roadmap

- [x] Project proposal
- [x] UI prototype (menu, human mode, agent mode)
- [x] Conventions note (coordinates, facing, percepts, scoring)
- [x] World and rules engine with tests
- [x] Map generator with solvability check
- [x] Connect the UI to the real game (human mode)
- [x] AI agent reasoning
- [x] Connect the UI to the agent and its reasoning panel
- [x] Game-over and win screens
- [x] Art, animation and sound
- [x] Evaluation across many seeds

## Inspiration and credits

- **[itch.io](https://itch.io/):** the indie 2D and pixel-art games that inspired the look and feel.
- **[Kenney's Game Icons](https://kenney.nl/assets/game-icons):** inspiration for the clean, readable icon style. Kenney's assets are free to use under the CC0 public domain licence.
- **Font:** [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) by CodeMan38, under the SIL Open Font License.
- **Pixel art and sound effects:** created for this project.

## Author

**M. Jaffer**: semester project

GitHub: [Jaffer-29](https://github.com/Jaffer-29)

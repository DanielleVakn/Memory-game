[memory-game-README.md](https://github.com/user-attachments/files/27410489/memory-game-README.md)
# Memory Game

A graphical memory card-matching game built in Python using a custom `Draw` library. Players flip cards on a 5×6 grid to find matching pairs, racing against a move limit before the board resets.

## How it works

- The board is a **5×6 grid of 30 cards** representing 15 unique image pairs, shuffled randomly at the start of each round
- All cards are revealed face-up for **10 seconds** at the start so the player can memorize positions
- The player then has **35 moves** to match all 15 pairs
- Each turn: click two cards — if they match, they're replaced with a match image and stay visible; if not, they flip back face-down
- The game ends with **"YOU WON!"** if all 15 pairs are matched, or **"GAME OVER!"** if moves run out

## Features

- Randomized board on every new round via `random.shuffle`
- Click-based input with coordinate-to-grid translation
- Real-time score and moves-left display during gameplay
- Timed card reveal at game start (10s) and between flips (2s) using `time.sleep`
- Graceful handling of invalid clicks (already-matched cards, clicking the same card twice)

## How to run

Requires the `Draw` library and image assets (`.gif` files for each card + `cover.gif` + `match.gif`) in the same directory.

```bash
python memory_game.py
```

## Game flow

```
Start → Show all cards (10s) → Player clicks two cards → Match? → Stay visible
                                                        → No match? → Flip back
                             → Repeat until 15 matches (WIN) or 0 moves (LOSE)
```

## Tech

Python · Graphics (Draw library) · Game Logic · Randomization · Event Handling

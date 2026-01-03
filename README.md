# UNO (Python) — 3 Player Console Game

A simple **3-player UNO-style** console game made in Python.  
Players take turns choosing a card from their hand to place into the discard pile.

> Note: This version focuses on the turn flow + placing cards. It does **not** fully enforce official UNO rules (ex: matching color/number, special card effects, drawing cards, etc.).

---

## Features
- Deals **7 random cards** to each of the 3 players
- Picks a starting **number card** for the discard pile (no skip/reverse/+2/+4/wild to start)
- Console-based turn system:
  - **[A] Enter your move**
  - **[B] Skip turn**
- Prints “UNO!” when a player is close to winning

---

## Files
- `main-2.py`  
  Starts the game, distributes cards, sets up the discard pile, and runs the turn cycle.

- `design.py`  
  Contains the UNO `draw_pile`, player hands (`player1_cards`, `player2_cards`, `player3_cards`), the `discard_pile`, and the turn functions:
  - `operate_player1()`
  - `operate_player2()`
  - `operate_player3()`

---

## How to Run
### Run locally (recommended)
1. Make sure you have Python 3 installed.
2. Put `main.py` and `design.py` in the **same folder**.
3. Run:

```bash
python main.py

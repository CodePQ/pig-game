# Pig

A command-line dice game written in Python. This is the two-dice version of Pig (sometimes called "Big Pig"). It's a push-your-luck game: roll for points, but don't get greedy.

## Rules

- Players take turns. On your turn you roll **two dice** as many times as you like.
- If **neither die is a 1**, add the sum of both dice to your **turn total**.
- If **one die is a 1**, your turn ends and you lose your turn total.
- If **both dice are 1s** (snake eyes), your turn ends and you lose your **entire banked score**.
- At any point you can **hold** to add your turn total to your banked score and pass the turn.
- First player to reach **100** points wins.

## Getting Started

You'll need Python 3.10 or newer.

```bash
git clone https://github.com/CodePQ/pig-game.git
cd pig-game
python main.py
```

## Your Task

Build the game from scratch. Work through these milestones in order, and get each one working before moving on.

1. **Dice rolling:** write a function that rolls two dice and returns the result.
2. **One turn:** let a single player roll or hold, and track the turn total.
3. **Full game:** two players alternate turns, keep banked scores, and the game ends at 100.
4. **Clean input:** handle bad input (typos, empty input) without crashing.
5. **Computer opponent:** write a simple bot, for example "hold once the turn total reaches 20".

## Stretch Goals

- Let the player choose the target score and the number of players.
- Add the doubles twist: rolling matching dice (other than snake eyes) is worth extra.
- Run thousands of bot-vs-bot games and compare strategies. Which hold threshold wins most?
- Add tests with `pytest` for the dice and scoring logic.

## Tips

- Keep game logic (rolling, scoring) separate from input/output (`print`, `input`). It makes testing and changing the rules much easier.
- Use `random.randint(1, 6)` for each die.
- Start simple. A working text game beats a fancy broken one.

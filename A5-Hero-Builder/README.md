# Hero Builder Toolkit

## Project overview
A menu-driven RPG toolkit that creates hero descriptions, rolls randomized weapon damage with an optional bonus, and calculates whether a player has earned enough XP to level up.

## Skills demonstrated
Functions, default parameters, return values, randomization, conditionals and menu loops.

## How to run
Requires Python 3. No third-party packages are needed. Open a terminal in this project folder and run:

```bash
python hero_builder.py
```

Choose options 1, 2 or 3 to create a hero, roll damage or level up. Enter Q to quit. Use integers for numeric prompts.

## Résumé bullet
Built an interactive Python RPG toolkit with reusable functions, default parameters, randomized damage calculations, and experience-based leveling logic.

## Career Map discussion
**Why do well-designed functions return values instead of printing them?**

Returning values makes functions more reusable because other parts of the program can use the results. In my Hero Builder assignment, the `level_up()` function returns the player’s level so the program can determine whether the player leveled up. If the function only printed the result, it would be harder to use that information elsewhere in the program.

## Attribution
Course assignment for ITSS 3311. ChatGPT assisted with drafting this README, résumé bullet, and discussion response. Original code was preserved for this portfolio; any earlier assistance or outside code should be disclosed according to course rules.

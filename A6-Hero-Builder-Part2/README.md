# Hero Builder Part 2

## Project overview
An extension of the RPG toolkit that validates hero names, IDs and guild emails using regular expressions and saves or loads a hero using a local text file. It handles a missing save file and retains the original toolkit menu. The save file is written during initial hero creation.

## Skills demonstrated
Regular expressions, fullmatch(), validation loops, file reading and writing, and FileNotFoundError handling.

## How to run
Requires Python 3. No third-party packages are needed. Open a terminal in this project folder and run:

```bash
python hero_builder_part2.py
```

Enter a name such as Alex, an ID such as ABC123, and a fictional email such as alex@example.com. Choose a role. The program creates hero_save.txt in the working directory. Run again to load the saved hero.

## Résumé bullet
Enhanced a Python RPG application by implementing regular expression validation, file-based data persistence, and missing-file exception handling.

## Career Map discussion
**What is an ETL pipeline and how is it different from an ELT pipeline?**

ETL stands for Extract, Transform, and Load. It involves collecting data, cleaning or transforming it, and then storing it in a destination. ELT loads the data before transforming it. My Hero Builder assignment follows a similar pattern to ETL because it validates information such as names, IDs, and emails before saving them to a file.

## Attribution
Course assignment for ITSS 3311. ChatGPT assisted with drafting this README, résumé bullet, and discussion response. Original code was preserved for this portfolio; any earlier assistance or outside code should be disclosed according to course rules.

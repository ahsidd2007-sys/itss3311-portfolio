# Student Grade Book Lookup

## Project overview
A Python program that looks up student records, calculates average and highest grades, counts grades above average, and displays a descending sorted copy. It can add a missing student and parse comma-separated grades. New records are held in memory only.

## Skills demonstrated
Dictionaries, lists, loops, membership checks, integer conversion, aggregate statistics and sorting.

## How to run
Requires Python 3. No third-party packages are needed. Open a terminal in this project folder and run:

```bash
python grade_book_lookup.py
```

Run the program and enter `George` to look up an existing student, or enter a new name and choose Y to add grades.

## Résumé bullet
Developed a Python grade book application using dictionaries and lists to manage student records, calculate grade statistics, and sort academic performance data.

## Career Map discussion
**Why does it matter whether a function changes the original data or works on a copy?**

Working on a copy allows you to organize or analyze data without changing the original information. In my grade book assignment, I used `sorted()` to display grades from highest to lowest while keeping the original list unchanged. This is important in businesses because they may need to generate reports without modifying their original records.

## Attribution
Course assignment for ITSS 3311. ChatGPT assisted with drafting this README, résumé bullet, and discussion response. Original code was preserved for this portfolio; any earlier assistance or outside code should be disclosed according to course rules.

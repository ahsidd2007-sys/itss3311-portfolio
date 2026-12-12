# Hero Builder Part 2

## Project Description

Expanded my original Hero Builder program by adding input validation and the ability to save and load hero information. The program checks whether the hero's name, ID, and email are in the correct format. If the information is invalid, the user is asked to enter it again. The program also saves hero information to a text file so it can be loaded the next time the program runs.

## Skills Used

I used regular expressions to validate the user's name, ID, and email. I used while loops to continue asking for information until the user entered valid information. I also used file reading and writing to save and load hero information and exception handling to handle missing save files.

## Real World Connection

Businesses use input validation to make sure information is entered correctly before it is stored. An example of this is websites checking whether a user's email is in the correct format before creating an account. Businesses also save customer information so it can be accessed again without having to enter the same information multiple times.

## Discussion Question

What is an ETL pipeline and how is it different from an ELT pipeline?

ETL stands for Extract, Transform, and Load. It collects data, processes it, and then stores it. ELT is different because it stores the data before processing it. My Hero Builder program uses a similar process to ETL because it collects information from the user and validates it before saving it to a file.

## Resume Bullet

Enhanced a Python application by implementing regular expressions, input validation, file reading and writing, and exception handling to manage and store user information.

## How to Run

Requires Python 3. Download the Python file and open it in a Python editor such as VS Code. You can also run the following command from the project folder:

```bash
python hero_builder_part2.py
```

Run the program and enter the requested hero information or load a previously saved hero. Use sample information rather than personal details.

## AI Assistance

I used ChatGPT to help polish this README, discussion response, and resume bullet.

## Screenshot

![Hero Builder Part 2 Running](A6%20screenshot.png)

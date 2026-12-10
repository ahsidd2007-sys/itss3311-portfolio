# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Abdulhaadi Siddiqui
# Date: 10/12/2026
# File: hero_builder_part2.py
#
# Description:
# Extends Assignment 5's Hero Builder with input
# validation and the ability to save and load heroes.

import random
import re
def create_hero(name, role="Warrior"):
    return name + " the " + role
def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100

    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

# The ID must contain exactly three letters followed by three digits.
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", code))

def is_valid_email(email):
    return bool(re.fullmatch(r"\w+@\w+\.[A-Za-z]+", email))
loaded = False

try:
    with open("hero_save.txt", "r") as f:
        line = f.read()

    choice = input("Saved hero found. Load it? (Y/N): ")

    if choice.upper() == "Y":
        saved_info = line.split(",")
        name = saved_info[0]
        role = saved_info[1]
        email = saved_info[3]
        hero_id = saved_info[2]

        print("Welcome back,", name)
        print("Role:", role)
        print("Hero ID:", hero_id)
        print("Email:", email)

        loaded = True

except FileNotFoundError:
    print("No saved hero found. Let's create one!")

if not loaded:
    name = input("Enter hero name: ")

    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    hero_id = input("Enter hero ID: ")

    while not is_valid_id(hero_id):
        print("Invalid hero ID. Try again.")
        hero_id = input("Enter hero ID: ")

    email = input("Enter guild email: ")

    while not is_valid_email(email):
        print("Invalid email. Try again.")
        email = input("Enter guild email: ")

    use_default_role = input("Use default role (Warrior)? (Y/N): ")

    if use_default_role.upper() == "Y":
        role = "Warrior"
    else:
        role = input("Choose custom role: ")

    description = create_hero(name, role)
    print(description)

    with open("hero_save.txt", "w") as f:
        f.write(name + "," + role + "," + hero_id + "," + email)
    print("Hero saved!")


playing = True

while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        user_name = input("Choose a name: ")
        while not is_valid_name(user_name):
            print("Invalid name -- letters and spaces only. Try again.")
            user_name = input("Choose a name: ")
        use_default_role = input("Use default role (Warrior)? (Y/N): ")

        if use_default_role.upper() == "Y":
            print(create_hero(user_name))
        else:
            custom_role = input("Choose custom role: ")
            print(create_hero(user_name, custom_role))

    elif choice == "2":
        weapon = input("Enter weapon: ")
        use_default_bonus = input("Use default bonus (0)? (Y/N): ")

        if use_default_bonus.upper() == "Y":
            total, message = roll_damage(weapon)
            print(message)
        else:
            custom_bonus = int(input("Enter bonus: "))
            total, message = roll_damage(weapon, custom_bonus)
            print(message)

    elif choice == "3":
        current_level = int(input("Enter current level: "))
        use_default_xp = input("Use default XP gain (50)? (Y/N): ")

        if use_default_xp.upper() == "Y":
            new_level = level_up(current_level)
        else:
            custom_xp = int(input("Enter XP earned: "))
            new_level = level_up(current_level, custom_xp)

        if new_level > current_level:
            print("You leveled up to level", new_level)
        else:
            print("Not enough XP to level up. Still level", current_level)

    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False

    







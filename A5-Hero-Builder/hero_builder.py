# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: [Abdulhaadi Siddiqui]
# Date: [10/05/2026]
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random
def create_hero(name, role="Warrior"):
    return name + " the " + role
def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    # Add the random base damage and bonus together to get the final damage
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level
playing = True

while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")
    if choice == "1":
        user_name=input("choose a name")
        use_default_role = input("Use default role (Warrior)? (Y/N): ")
        if use_default_role.upper()== "Y":
              print(create_hero(user_name))
        else: 
            custom_role=input("choose custom role")
            print(create_hero(user_name, custom_role))
    elif choice == "2":
         weapon = input("Enter weapon: ")
         use_default_bonus = input("Use default bonus (0)? (Y/N): ")
         if use_default_bonus.upper()=="Y":
            total, message = roll_damage(weapon)
            print(message)
         else:
             custom_bonus = int(input("Enter bonus: "))
             total, message = roll_damage(weapon, custom_bonus)
             print(message)
    elif choice == "3":
         current_level = int(input("Enter current level: "))
         use_default_xp = input("Use default XP gain (50)? (Y/N): ")
         if use_default_xp.upper()=="Y":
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
        
             
            
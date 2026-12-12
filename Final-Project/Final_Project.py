# ITSS 3311 Final Project: Text Adventure Game
# Author: Abdulhaadi Siddiqui
# Date: December 9, 2026
# Description: A basketball player's journey from high school to the NBA.
# Original CYOA story developed by Abdulhaadi Siddiqui and Hasan Mir.
# AI assistance: ChatGPT helped with debugging, function implementation
# and game logic.


STORY = {
    "start": (
        "You are a high school basketball player with dreams of making "
        "the NBA. Will you graduate or reclass to obtain more offers?"
    ),
    "reclass": (
        "You reclass and establish yourself as a top prospect. "
        "You receive offers from UTD and UNT."
    ),
    "graduate": (
        "You graduate from high school. You can play overseas "
        "or play Division I college basketball at UCLA."
    ),
    "utd": (
        "You finish your first year at UTD as a solid starter. "
        "You have an opportunity to transfer to UMD."
    ),
    "umd": (
        "After playing at UMD for a year you are ready to declare "
        "for the NBA draft."
    ),
    "unt": (
        "You become a starter for UNT and decide your next move."
    ),
    "unt_draft": (
        "Draft day arrives but no NBA team selects you. "
        "You have an opportunity to continue your career overseas."
    ),
    "overseas": (
        "You play overseas and receive an offer from the "
        "Washington Wizards' G League team."
    ),
    "g_league": (
        "Your performance in the G League earns you an opportunity "
        "to sign a 10 day NBA contract with the Washington Wizards."
    ),
    "ten_day": (
        "You receive a 10 day NBA contract. You must decide whether "
        "to commit to Washington or explore better opportunities."
    ),
    "better_options": (
        "You explore other NBA opportunities hoping to secure a "
        "better contract. Your current 10 day deal expires and no "
        "other team offers you a contract."
    ),
    "ucla": (
        "You graduate from UCLA after a successful college career. "
        "You are ready to declare for the NBA draft."
    )
}


# Available choices

CHOICES = {
    "start": {
        1: ("Graduate high school", "graduate"),
        2: ("Reclass and obtain more offers", "reclass")
    },
    "reclass": {
        1: ("Play for UTD", "utd"),
        2: ("Play for UNT", "unt")
    },
    "graduate": {
        1: ("Play overseas", "overseas"),
        2: ("Play Division I basketball at UCLA", "ucla")
    },
    "utd": {
        1: ("Enter the transfer portal and go to UMD", "umd")
    },
    "umd": {
        1: ("Declare for the NBA draft", "denver_ending")
    },
    "unt": {
        1: ("Declare for the NBA draft", "unt_draft")
    },
    "unt_draft": {
        1: ("Continue your career overseas", "overseas")
    },
    "overseas": {
        1: ("Accept the G League contract", "g_league")
    },
    "g_league": {
        1: ("Accept the 10 day NBA contract", "ten_day")
    },
    "ten_day": {
        1: ("Look for better contract opportunities", "better_options"),
        2: ("Commit to the Washington Wizards", "wizards_ending")
    },
    "better_options": {
        1: ("Return to the G League and develop your skills", "g_league")
    },
    "ucla": {
        1: ("Declare for the NBA draft", "dallas_ending")
    }
}


# Game endings

ENDINGS = {
    "denver_ending": (
        "You are drafted late in the second round by the Denver Nuggets!"
    ),
    "wizards_ending": (
        "You prove yourself as a valuable asset and earn a standard "
        "NBA contract with the Washington Wizards!"
    ),
    "dallas_ending": (
        "You are drafted first overall by the Dallas Mavericks!"
    )
}


# Player history

choices = []


# Functions

def get_name():
    while True:
        name = input("Enter your name: ").strip()

        if name != "":
            return name

        print("Please enter a name.")


def print_welcome(name):
    print("\nWelcome to NBA Career Journey " + name + "!")
    print("Make career decisions to achieve your dream of playing in the NBA.")
    print("Enter the number of an available choice.")
    print("Enter B to go back or R to restart your career.")
    print("There are three possible NBA team endings.")


def get_story(path):
    return STORY[path]


def get_choices(path):
    return CHOICES[path]


def start_game():
    choices.clear()
    input("\nPress Enter to start your NBA journey...")
    return make_choice("start")


def make_choice(path):
    print("\n" + get_story(path))
    available_choices = get_choices(path)

    for number in available_choices:
        print(str(number) + ". " + available_choices[number][0])

    print("B. Go back")
    print("R. Restart game")

    while True:
        answer = input("Enter your choice: ").strip().upper()

        if answer == "B":
            if len(choices) > 0:
                return choices.pop()

            print("You are already at the beginning of your journey.")
            continue

        if answer == "R":
            choices.clear()
            print("Restarting your NBA journey...")
            return "start"

        try:
            number = int(answer)

        except ValueError:
            print("Please enter a valid number or B or R.")
            continue

        if number in available_choices:
            choices.append(path)
            return available_choices[number][1]

        print("That option is not available. Please try again.")


def play_again():
    while True:
        replay = input("Would you like to play again? (Y/N): ")
        replay = replay.strip().upper()

        if replay == "Y" or replay == "N":
            return replay

        print("Please enter Y or N.")


def print_end_message(name, ending):
    print("\n" + ENDINGS[ending])
    print("Congratulations " + name + "! Welcome to the NBA!")


# Main program

def main():
    name = get_name()
    print_welcome(name)

    while True:
        current_path = start_game()

        while current_path not in ENDINGS:
            current_path = make_choice(current_path)

        print_end_message(name, current_path)

        replay = play_again()

        if replay != "Y":
            print("Thank you for playing " + name + "!")
            break


if __name__ == "__main__":
    main()
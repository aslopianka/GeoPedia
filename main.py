"""
The main script handles the interaction with the user. It
displays the menu, takes user input, defines the game flow, and
calculates the score.
"""

import country_information
import leader_board
from open_ai_client import get_guess_evaluation
from utils import color_text
import menu_component


MAX_TRIES = 3


def validate_int_input(input_str):
    """Takes a string input and returns it as an integer."""
    try:
        return int(input_str)
    except ValueError:
        return None


def start_game():
    """
    Defines the game flow by handling game rounds and attempts per
    round. Shows the game hints and validates user input to determine when
    the user solves the puzzle and returns the total points accordingly.
    """

    points = 0
    rounds = None
    while not rounds or rounds <= 0:
        rounds = validate_int_input(input(color_text("Please enter the number of rounds you'd like to play: ", "MENU")))
    for i in range(1, rounds + 1):
        country = country_information.get_random_country()
        country_name = country.name
        guess_count = 0
        hints = country_information.get_random_hints(country)
        is_correct = False

        #print(country_name)
        print(color_text(f"\nRound {i} started!", 'INPUT'))
        print(f"\nHere's your first clue: ")
        print(color_text(f"{hints[guess_count]}", "INPUT"))

        while True and guess_count < MAX_TRIES:
            guess = input("\nWhich country are we looking for?\n")
            guess_count += 1
            if guess.lower() == country_name.lower() or get_guess_evaluation(guess, country_name):
                is_correct = True
                break
            else:
                if guess_count < MAX_TRIES:
                    hint = hints[guess_count]
                    print(color_text(f"Not quite..\n", "ERROR"))
                    print(f"Here's your next hint:")
                    print(color_text(f"{hint}", "INPUT"))

        points += calculate_points_and_print_result(is_correct, guess_count, country_name)

    print(color_text(f"You've made it! Your final score is {points}!\n", "SUCCESS"))
    player = input(color_text("Please enter your name: ", "MENU"))
    leader_board.update_and_show_leader_board(player, points, )


def calculate_points_and_print_result(is_correct, guess_count, country_name):
    """
    Calculates and prints points for each round in the game, depending on the number of
    attempts the user takes to solve the puzzle.
    """
    if is_correct:
        print(color_text(f"\nYes, {country_name} is correct. Good job! 👍🏼", "SUCCESS"), end=" ")
        points = 0
        if guess_count == 1:
            points = 10
        elif guess_count == 2:
            points = 5
        elif guess_count == 3:
            points = 1
        print(color_text(f"+{points} points", "SUCCESS"))
        return points
    else:
        print(color_text(f"Sorry, the correct answer would have been {country_name}. −1 point.", "ERROR"))
        return -1


def quit_game():
    """Exits the game."""
    print(color_text("Thank you for playing!", "MENU"))
    print(color_text("If you have any feedback, please let us know.", "MENU"))
    exit()


def open_instructions():
    """Fetches and displays the game instructions."""
    with open("game_instructions", "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith("🌍 GeoPedia"):
                print(f"\033[34m{line}\033[0m")
            elif line.startswith("🎮 Gameplay"):
                print(f"\033[34m{line}\033[0m")
            elif line.startswith("Failure"):
                print(f"\033[31m{line}\033[0m")
            elif line.startswith("Success"):
                print(f"\033[32m{line}\033[0m")
            else:
                print(line, end="")

    input("\nHit Enter to go back to menu...")
    menu_component.user_menu()


def main():
    """
    Shows the menu
    """
    menu_component.user_menu()


if __name__ == "__main__":
    main()
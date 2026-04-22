"""
Leader Board: writes, reads and displays the leader board.
"""

import json
from utils import color_text

WORST_POSSIBLE_SCORE = -9999


def get_leader_board():
    """ Returns the leader board as a dictionary or None if the file doesn't exist."""
    try:
        with open("leader_board.json") as json_file:
            return json.load(json_file)
    except FileNotFoundError:
        return None


def update_and_show_leader_board(player, score):
    """ Updates the leader board and prints it."""
    leader_board = get_leader_board() or {}
    player_name = player or f"Player {len(leader_board) + 1}"
    leader_board[player_name] = max(score, leader_board.get(player_name, WORST_POSSIBLE_SCORE))

    with open("leader_board.json", "w") as json_file:
        json.dump(leader_board, json_file, indent=4)

    print_leader_board()


def print_leader_board():
    """ Prints the leader board."""
    import menu_component
    print(color_text("\nLeader Board:\n", "MENU"))

    leader_board = get_leader_board() or {}
    sorted_leader_board = dict(sorted(leader_board.items(), key=lambda x: x[1], reverse=True))

    medals = ["🥇", "🥈", "🥉"]

    for i, (player, score) in enumerate(sorted_leader_board.items()):
       if i == 3:
           print()

       prefix = medals[i] if i < 3 else f"{i+1}."
       print(f"{prefix} {player}: {score} points")

    input(color_text("\nHit Enter to go back to menu...", "MENU"))
    menu_component.user_menu()

from prompt_toolkit import prompt
from prompt_toolkit.key_binding import KeyBindings
import os
import leader_board
from utils import color_text


def user_menu():
    """Displays the main menu and handles user input."""
    import main


    kb = KeyBindings()
    state = {"selection": 0}
    options = ["Start game", "Instructions", "Leader Board", "Exit"]


    actions = {
        "Start game": main.start_game,
        "Instructions": main.open_instructions,
        "Leader Board" : leader_board.print_leader_board,
        "Exit": main.quit_game,
    }


    def render():
        """Renders the menu options."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print(color_text("******* Welcome to GeoPedia! *******", "MENU"))
        for i, option in enumerate(options):
            prefix = "👉 " if i == state["selection"] else "  "
            print(f"{prefix}{option}")


    @kb.add("up")
    def pressed_key_up(event):
        """Handles the up arrow key press."""
        state["selection"] = (state["selection"] - 1) % len(options)
        render()


    @kb.add("down")
    def pressed_key_down(event):
        """Handles the down arrow key press."""
        state["selection"] = (state["selection"] + 1) % len(options)
        render()


    @kb.add("enter")
    def make_selection(event):
        """Handles the enter key press to make a selection."""
        event.app.exit(result=options[state["selection"]])


    render()
    result = prompt("", key_bindings=kb)
    actions[result]()
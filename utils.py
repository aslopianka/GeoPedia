""" Holds utility functions """

from rapidfuzz import process


def color_text(text, color_code):
    """
    returns colored text based on color code
    """
    colors = {
        "ERROR": 31, #red
        "SUCCESS": 32, #green
        "MENU": 34, #blue
        "INPUT": 35 #purple
    }
    code = colors.get(color_code, "MENU")
    return f"\033[{code}m{text}\033[0m"

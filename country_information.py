""" Handles all the country information and hint generation."""

import random
from countryinfo import CountryInfo
import pycountry
import open_ai_client
import wikipedia_client
from main import MAX_TRIES

HINT_CATEGORIES = ["Summary", "Continent","Neighbors", "Flag", "Capital"]


def get_country_list():
    """Returns a list of all countries in the world."""
    return list(pycountry.countries)


def get_random_country():
    """Returns a random country from the list of countries."""
    country_list = get_country_list()
    return random.choice(country_list)


def get_neighbors_hint(country):
    """Returns a hint for the user to guess the country's neighbors."""
    neighbors = list(map(lambda x: x.name(), CountryInfo(country.name).neighbors()))
    return f"The neighboring countries are: {neighbors}" if neighbors else "The country has no neighbors."


def get_random_hints(country):
    """Returns a list of 3 random hints for the user to guess the country"""
    cat_copy = HINT_CATEGORIES.copy()
    random_hints = []

    for i in range(MAX_TRIES):
        current_cat_index = random.choice(range(len(cat_copy)))
        current_cat = cat_copy.pop(current_cat_index)
        hints = {
            "Summary": open_ai_client.transform_summary(wikipedia_client.get_summary(country.name), country.name),
            "Continent": f"The country is on the continent: {CountryInfo(country.name).region()}",
            "Neighbors": get_neighbors_hint(country),
            "Flag": f"The country's flag is: {country.flag}",
            "Capital": f"The capital of this country is: {CountryInfo(country.name).capital()}",
        }

        random_hints.append(hints[current_cat])

    return random_hints



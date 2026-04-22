"""Module for getting country summaries from wikipedia."""

import wikipedia
from wikipedia import DisambiguationError
from wikipedia.exceptions import WikipediaException


def get_summary(country_name):
    """Gets a summary of a country from wikipedia."""
    try:
        return wikipedia.summary(country_name, sentences=2, auto_suggest=False)
    except DisambiguationError:
        return search_and_get_summary(country_name)
    except WikipediaException:
        return "" # summary is created by openai


def search_and_get_summary(country_name):
    """Searches for a country and returns its summary."""
    result = wikipedia.search(f"country {country_name}")
    return get_summary(result[0])

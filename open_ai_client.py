"""
An OpenAI singleton to generate data for the game.
"""

from dotenv import load_dotenv
from openai import OpenAI
from openai import APIError
from openai.types.chat import ChatCompletionDeveloperMessageParam, ChatCompletionUserMessageParam
from loader import Loader


_client = None


def get_client():
    """ Returns the client if initialized, otherwise initialize it. """
    global _client
    load_dotenv()
    if _client is None:
        _client = OpenAI()
    return _client


def transform_summary(summary, country):
    """ Transforms the summary from wikipedia to remove the country name. """
    try:
        client = get_client()
        developer_message: ChatCompletionDeveloperMessageParam = {"role": "system", "content": "You are a quiz master"}
        user_message: ChatCompletionUserMessageParam = {
                "role": "user",
                "content": f"""Rewrite the following text so that it can be used in a guessing game.
                Rules:
                - ONLY the summary text, do not mention Guess the country in the text.
                - Do NOT mention the country’s name.
                - Do NOT editorialize the summary - provide only the facts.
                - Do NOT mention the name of country: {country}.
                - Do NOT include obvious identifiers such as capital city, neighbours, major landmarks, or uniquely identifying phrases.
                - Preserve general, non-obvious descriptive information.
                - Keep the summary natural and engaging.
                - Limit the result to 200 characters maximum.
                - If the summary is empty, please create one matches the requirements above for the country {country}
                Original text:
                {summary}"""
            }

        loader = Loader()
        loader.start()
        completion = client.chat.completions.create(
            model="gpt-5-nano",
            messages=[developer_message, user_message],
            reasoning_effort="minimal",
            max_completion_tokens=80
        )
        loader.stop()

        return completion.choices[0].message.content
    except APIError as e:
        print(f"Error transforming summary: {e}")
        return summary.replace(country, "_____")


def get_guess_evaluation(guess, country):
    """ Returns the evaluation of the guess. """
    try:
        client = get_client()
        developer_message: ChatCompletionDeveloperMessageParam = {"role": "system", "content": "You are a quiz master"}
        user_message: ChatCompletionUserMessageParam = {
            "role": "user",
            "content": f""" You are validating a country guess.
            Task: Decide if two country names refer to the SAME country.
            Return ONLY: "True" or "False"
            Rules:
            - Normalize both inputs: lowercase, remove accents.
            - Ignore simple typos and not important part of the name i.e. Republic of the Congo and Congo are the same.
            - Accept common names for a country if they are referring to the same country. i.e. Holy See and Vatican
            - Translate both to standard English country names.
            - If there are multiple countries with the same name, return true. i.e. Virgin Islands Uk vs US
            - If not the same country → return false.
            - Do NOT be lenient.
            Country: {country}
            Guess: {guess}
                    """
        }

        loader = Loader()
        loader.start("Evaluating guess...")
        completion = client.chat.completions.create(
            model="gpt-5-nano",
            messages=[developer_message, user_message],
        )
        loader.stop()

        return completion.choices[0].message.content == "True"

    except APIError as e:
        print(f"Error evaluating guess: {e}")
        return False

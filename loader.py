"""Holds loader class."""

from yaspin import yaspin

class Loader:


    def __init__(self):
        """Generic loader class."""
        self.spinner = None


    def start(self, text="Calling OpenAI..."):
        """Starts the loader."""
        self.spinner = yaspin(text=text)
        self.spinner.start()


    def stop(self):
        """Stops the loader."""
        if self.spinner:
            self.spinner.stop()
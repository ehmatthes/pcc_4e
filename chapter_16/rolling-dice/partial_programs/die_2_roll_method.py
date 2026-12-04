from random import randint
from dataclasses import dataclass

@dataclass
class Die:
    """A class representing a single die."""
    num_sides: int = 6

    def roll(self):
        """Return a random value between 1 and number of sides."""
        return randint(1, self.num_sides)

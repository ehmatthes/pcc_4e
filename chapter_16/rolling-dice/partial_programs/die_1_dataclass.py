from dataclasses import dataclass

@dataclass
class Die:
    """A class representing a single die."""
    num_sides: int = 6

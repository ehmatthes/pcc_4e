import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, settings, x=0, y=0):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.settings = settings

        # Load the alien image and set its rect attribute.
        self.image = pygame.image.load("images/alien.png")
        self.rect = self.image.get_frect()
        self.rect.x, self.rect.y = x, y

    def update(self):
        """Move the alien horizontally."""
        self.rect.x += (
            self.settings.alien_speed * self.settings.fleet_direction)

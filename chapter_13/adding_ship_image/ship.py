import pygame

class Ship:
    """A class to manage the player's ship."""

    def __init__(self, settings, screen):
        """Initialize the ship and set its starting position."""
        self.settings = settings
        self.screen = screen

        # Load the ship image, and get its rect.
        self.image = pygame.image.load("images/ship.png")
        self.rect = self.image.get_frect()

        # Start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen.get_rect().midbottom

    def draw(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

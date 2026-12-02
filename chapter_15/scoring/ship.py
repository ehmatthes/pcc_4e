import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    """A class to manage the player's ship."""

    def __init__(self, settings, screen):
        """Initialize the ship and set its starting position."""
        super().__init__()
        self.settings = settings
        self.screen = screen

        # Load the ship image, and get its rect.
        self.image = pygame.image.load("images/ship.png")
        self.rect = self.image.get_frect()
        self.center_ship()

    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen.get_rect().midbottom

    def draw(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Update the ship's position."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT] and self.rect.right < self.screen.width:
            self.rect.x += self.settings.ship_speed
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.settings.ship_speed

import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, settings, ship):
        """Initialize the bullet."""
        super().__init__()
        self.settings = settings

        # Load the image, and get its rect.
        self.image = pygame.image.load("images/bullet.png")
        # self.image = pygame.transform.scale_by(self.image, (1000, 1))
        self.rect = self.image.get_frect()

        # Align the bullet with the ship.
        self.rect.midtop = ship.rect.midtop

    def update(self):
        """Move the bullet up the screen."""
        self.rect.y -= self.settings.bullet_speed

class Settings:
    """A class to manage all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings.
        self.screen_width, self.screen_height = 1200, 800
        self.bg_color = (230, 230, 230)

        # Ship settings.
        self.ship_speed = 2.5

        # Bullet settings.
        self.bullet_speed = 5.0
        self.bullets_allowed = 5

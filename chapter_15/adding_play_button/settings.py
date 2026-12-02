class Settings:
    """A class to manage all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings.
        self.screen_width, self.screen_height = 1200, 800
        self.bg_color = (230, 230, 230)

        # Ship settings.
        self.ship_speed = 2.5
        self.extra_ships = 3

        # Bullet settings.
        self.bullet_speed = 5.0
        self.bullets_allowed = 5

        # Alien settings.
        self.alien_speed = 1.5
        self.fleet_drop_speed = 10
        # Fleet direction: 1 represents right, -1 represents left.
        self.fleet_direction = 1

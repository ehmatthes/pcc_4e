class Settings:
    """A class to manage all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings.
        self.screen_width, self.screen_height = 1200, 800
        self.bg_color = (230, 230, 230)

        # Ship, bullet, alien settings.
        self.extra_ships = 3
        self.bullets_allowed = 5
        self.fleet_drop_speed = 10

        # How quickly the game speeds up, and point values increase.
        self.speedup_scale = 1.2
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed = 2.5
        self.bullet_speed = 5.0
        self.alien_speed = 1.5
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self):
        """Increase speed settings and point values."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)

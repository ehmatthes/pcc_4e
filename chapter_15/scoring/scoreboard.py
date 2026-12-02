import pygame_menu
from pygame_menu import Menu
from pygame.sprite import Group

from ship import Ship

class Scoreboard:
    """A class to report scoring information."""

    def __init__(self, settings, screen, stats):
        """Initialize scorekeeping attributes."""
        self.settings = settings
        self.screen = screen
        self.stats = stats

        self.build_score_menu()
        self.build_hs_menu()
        self.build_ships_group()

    def build_ships_group(self):
        """Build a group to show how many ships are left."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.settings, self.screen)
            ship.rect.x = ship_number * ship.rect.width
            ship.rect.y = 0
            self.ships.add(ship)

    def build_hs_menu(self):
        """Build the high score menu."""
        menu_theme = pygame_menu.Theme(
        background_color=(0, 0, 0, 0),
            title=False,
        )

        self.hs_menu = Menu(
            "", 300, 50, theme=menu_theme, position=(50, 0))
        self.hs_label = self.hs_menu.add.label(self.stats.high_score)

    def build_score_menu(self):
        """Build the score menu."""
        menu_theme = pygame_menu.Theme(
            background_color=(0, 0, 0, 0),
            title=False,
            widget_alignment=pygame_menu.locals.ALIGN_RIGHT,
        )

        self.score_menu = Menu(
            "", 300, 100, theme=menu_theme, position=(100, 0))
        self.score_label = self.score_menu.add.label(self.stats.score)
        self.level_label = self.score_menu.add.label(self.stats.level)

    def update_level(self):
        """Update the level shown on the scoreboard."""
        self.level_label.set_title(self.stats.level)
        self.level_label.render()

    def update_score(self):
        """Update the score shown on the scoreboard."""
        rounded_score = round(self.stats.score, -1)
        score_str = f"{rounded_score:,}"

        self.score_label.set_title(score_str)
        self.score_label.render()

    def update_hs(self):
        """Update the high score on the scoreboard."""
        rounded_high_score = round(self.stats.high_score, -1)
        high_score_str = f"{rounded_high_score:,}"
        self.hs_label.set_title(high_score_str)
        self.hs_label.render()

    def draw(self):
        """Draw all the elements of the scoreboard."""
        self.score_menu.draw(self.screen)
        self.hs_menu.draw(self.screen)
        self.ships.draw(self.screen)

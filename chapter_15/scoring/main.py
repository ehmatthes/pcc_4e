import sys

import pygame
import pygame_menu
from pygame_menu import Menu

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
import sound_effects as se
from game_stats import GameStats
from scoreboard import Scoreboard

class AlienInvasion:
    """Overall class to manage the Alien Invasion game."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.stats = GameStats(self.settings)

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self.settings, self.screen)
        self.bullets = pygame.sprite.Group()
        self._create_fleet()

        # Start Alien Invasion in an inactive state.
        self.game_active = False
        self._build_main_menu()
        self.sb = Scoreboard(self.settings, self.screen, self.stats)

    def _build_main_menu(self):
        """Build the main menu."""
        menu_theme = pygame_menu.Theme(
            background_color=(0, 0, 0, 0),
            title=False,
            widget_background_color=(51, 117, 144),
        )
        self.menu = Menu("", 300, 150, theme=menu_theme)
        self.menu.add.button("Play", action=self._start_game)

    def _start_game(self):
        """Start a game."""
        self.menu.disable()
        pygame.mouse.set_visible(False)

        self.stats.reset_stats()
        self.settings.initialize_dynamic_settings()
        self.sb.update_score()
        self.sb.update_level()
        self.sb.build_ships_group()
        self.bullets.empty()
        self.fleet.empty()
        self._create_fleet()
        self.ship.center_ship()

        self.game_active = True

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_fleet()
            
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to game events."""
        events = pygame.event.get()

        if self.menu.is_enabled():
            self.menu.update(events)

        for event in events:
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    sys.exit()
                elif event.key == pygame.K_SPACE:
                    self._fire_bullet()

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if not self.game_active:
            return
        
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self.settings, self.ship)
            self.bullets.add(new_bullet)
            se.fire_bullet.play()

    def _update_bullets(self):
        """Update positions of bullets."""
        self.bullets.update()
        self._remove_old_bullets()
        self._check_hits()

    def _check_hits(self):
        """Check for bullets that hit aliens."""
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.fleet, True, True)

        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.update_score()
            self._check_high_score()
            se.alien_hit.play()
        
        # Reset if the fleet has been destroyed.
        if not self.fleet:
            self.bullets.empty()
            self.settings.increase_speed()
            self._create_fleet()

            # Increase level.
            self.stats.level += 1
            self.sb.update_level()

    def _check_high_score(self):
        """Check if there's a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.sb.update_hs()

    def _remove_old_bullets(self):
        """Get rid of bullets that have disappeared."""
        for bullet in self.bullets.copy():
            if bullet.rect.bottom < 0:
                self.bullets.remove(bullet)

    def _create_fleet(self):
        """Create the fleet of aliens."""
        self.fleet = pygame.sprite.Group()

        # Create a throwaway alien, to get its dimensions.
        alien = Alien(self.settings)
        alien_width, alien_height = alien.rect.size

        # Keep adding aliens until there's no room left.
        current_x, current_y = alien_width, alien_height
        while current_y < (self.screen.height - 3 * alien_height):
            while current_x < (self.screen.width - 2 * alien_width):
                new_alien = Alien(self.settings, current_x, current_y)
                self.fleet.add(new_alien)
                current_x += 2 * alien_width

            # Finished a row. Reset x value, and increase y value.
            current_x = alien_width
            current_y += 2 * alien_height

    def _update_fleet(self):
        """Update the positions of all aliens in the fleet."""
        self._check_fleet_edges()
        self.fleet.update()

        # Respond to aliens colliding with the ship.
        if pygame.sprite.spritecollideany(self.ship, self.fleet):
            self._reset_level()

        # Respond to aliens reaching the bottom of the screen.
        for alien in self.fleet:
            if alien.rect.bottom >= self.screen.height:
                self._reset_level()
                break

    def _reset_level(self):
        """Reset the current game level."""
        if self.stats.ships_left == 0:
            self.game_active = False
            self.menu.enable()
            return

        # Decrease ships left stat.
        self.stats.ships_left -= 1
        self.sb.build_ships_group()

        # Get rid of any remaining bullets and aliens.
        self.bullets.empty()
        self.fleet.empty()

        # Create a new fleet, and center the ship.
        self._create_fleet()
        self.ship.center_ship()

        # Pause, to let player regroup a moment.
        pygame.time.wait(500)

    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reached an edge."""
        for alien in self.fleet:
            if alien.rect.right >= self.screen.width or alien.rect.left <= 0:
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the entire fleet and change the fleet's direction."""
        for alien in self.fleet:
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1
        se.fleet_drop.play()

    def _update_screen(self):
        """Update images on the screen, and flip to new screen."""
        self.screen.fill(self.settings.bg_color)
        self.bullets.draw(self.screen)
        self.ship.draw()
        self.fleet.draw(self.screen)
        self.sb.draw()

        if self.menu.is_enabled():
            self.menu.draw(self.screen)

        pygame.display.flip()

if __name__ == "__main__":
    alien_invasion = AlienInvasion()
    alien_invasion.run_game()

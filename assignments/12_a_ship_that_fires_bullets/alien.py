import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien."""

    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()

        self.screen = ai_game.screen

        # Load alien image
        self.image = pygame.image.load(
            'assignments/12_a_ship_that_fires_bullets/images/alien.png'
        )

        # Resize alien
        self.image = pygame.transform.scale(
            self.image, (100, 100)
        )

        # Create alien rectangle
        self.rect = self.image.get_rect()

        # Position alien on right side
        self.rect.x = 1000
        self.rect.y = 450

        # Store exact horizontal position
        self.x = float(self.rect.x)
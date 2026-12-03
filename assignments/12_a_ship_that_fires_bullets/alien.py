
import pygame


class Alien(pygame.sprite.Sprite):

    def __init__(self, ai_game):
        super().__init__()

        self.screen = ai_game.screen
        self.alien_speed = ai_game.alien_speed

        # Load alien image
        self.image = pygame.image.load(
            "assignments/12_a_ship_that_fires_bullets/images/alien.png"
        ).convert_alpha()

        # Resize alien
        self.image = pygame.transform.scale(
            self.image, (100, 100)
        )

        # Get alien rectangle
        self.rect = self.image.get_rect()

        # Starting position
        self.rect.x = 1000
        self.rect.centery = 400

    def update(self):

        # Move alien left
        self.rect.x -= self.alien_speed
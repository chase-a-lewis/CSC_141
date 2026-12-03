
import pygame


class Alien(pygame.sprite.Sprite):

    def __init__(self, game):
        super().__init__()

        self.game = game

        # Load alien image
        self.image = pygame.image.load(
            "assignments/12_a_ship_that_fires_bullets/images/alien.png"
        ).convert_alpha()

        # Resize alien
        self.image = pygame.transform.scale(
            self.image, (100, 100)
        )

        # Position alien
        self.rect = self.image.get_rect()
        self.rect.x = 1000
        self.rect.y = 500

    def check_edges(self):

        screen_rect = self.game.screen.get_rect()

        if self.rect.right >= screen_rect.right:
            return True

        elif self.rect.left <= 0:
            return True

        return False

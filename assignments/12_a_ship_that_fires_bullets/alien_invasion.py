import sys
import pygame

from ship import Ship
from ship_attack import ShipAttack
from bullet import Bullet
from alien import Alien
from background_image import BackgroundImage


class AlienInvasion:

    def __init__(self):
        pygame.init()

        # Create game window
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("God of War 2D")

        # Load normal player image
        self.ship_image = Ship(self).image
        self.ship_image = pygame.transform.scale(
            self.ship_image, (200, 175)
        )

        # Load attack image
        self.ship_attack_image = ShipAttack(self).image
        self.shooting_image = pygame.transform.scale(
            self.ship_attack_image, (200, 175)
        )

        # Set current player image
        self.current_ship_image = self.ship_image

        # Shooting animation timer
        self.shooting_timer = 0

        # Set player position
        self.ship = self.ship_image.get_rect()
        self.ship.left = 50
        self.ship.centery = 400

        # Movement speed
        self.ship_speed = 5

        # Gravity settings
        self.gravity = 0.8
        self.vertical_velocity = 0

        # Jump settings
        self.jump_strength = -15
        self.on_ground = False

        # Ground position
        self.ground_y = 615

        # Load bullet image
        self.bullet_image = Bullet(self).image
        self.bullet_image = pygame.transform.scale(
            self.bullet_image, (150, 150)
        )

        # Bullet settings
        self.bullets = []
        self.bullet_speed = 10

        # Create alien group
        self.aliens = pygame.sprite.Group()

        # Create alien
        alien = Alien(self)
        self.aliens.add(alien)

        # Load background image
        self.background_image = BackgroundImage(self).image
        self.background_image = pygame.transform.scale(
            self.background_image, (1200, 800)
        )

        # Game clock
        self.clock = pygame.time.Clock()

    def run_game(self):

        while True:
            self.check_events()
            self.update_ship()
            self.update_bullets()
            self.update_screen()

    def check_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:

                # Jump using W or UP arrow
                if event.key == pygame.K_w or event.key == pygame.K_UP:

                    if self.on_ground:
                        self.vertical_velocity = self.jump_strength
                        self.on_ground = False

                # Shoot using SPACE
                elif event.key == pygame.K_SPACE:
                    self.fire_bullet()

    def update_ship(self):

        # Check which keys are being held
        keys = pygame.key.get_pressed()

        # Move right
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.ship.x += self.ship_speed

        # Move left
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.ship.x -= self.ship_speed

        # Keep player inside screen
        if self.ship.left < 0:
            self.ship.left = 0

        if self.ship.right > 1200:
            self.ship.right = 1200

        # Apply gravity
        self.vertical_velocity += self.gravity

        # Move player vertically
        self.ship.y += self.vertical_velocity

        # Check ground collision
        if self.ship.bottom >= self.ground_y:

            self.ship.bottom = self.ground_y
            self.vertical_velocity = 0
            self.on_ground = True

        else:
            self.on_ground = False

    def fire_bullet(self):

        # Create bullet slightly below player center
        bullet = self.bullet_image.get_rect(
            midleft=(self.ship.right, self.ship.centery + 12)
        )

        self.bullets.append(bullet)

        # Change player image to attack animation
        self.current_ship_image = self.shooting_image

        # Set attack animation duration
        self.shooting_timer = 10

    def update_bullets(self):

        # Move bullets
        for bullet in self.bullets:
            bullet.x += self.bullet_speed

        # Remove bullets outside screen
        for bullet in self.bullets[:]:

            if bullet.left > 1200:
                self.bullets.remove(bullet)

        # Return to normal player image
        if self.shooting_timer > 0:
            self.shooting_timer -= 1

        else:
            self.current_ship_image = self.ship_image

    def update_screen(self):

        # Draw background
        self.screen.blit(self.background_image, (0, 0))

        # Draw bullets
        for bullet in self.bullets:
            self.screen.blit(self.bullet_image, bullet)

        # Draw aliens
        self.aliens.draw(self.screen)

        # Draw player
        self.screen.blit(self.current_ship_image, self.ship)

        # Update display
        pygame.display.flip()

        # Limit game to 60 FPS
        self.clock.tick(60)


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
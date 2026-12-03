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

        # Player image
        self.ship_image = Ship(self).image
        self.ship_image = pygame.transform.scale(
            self.ship_image, (225, 175)
        )

        # Attack image
        self.ship_attack_image = ShipAttack(self).image
        self.shooting_image = pygame.transform.scale(
            self.ship_attack_image, (225, 175)
        )

        self.current_ship_image = self.ship_image
        self.shooting_timer = 0

        # Player position
        self.ship = self.ship_image.get_rect()
        self.ship.left = 50
        self.ship.centery = 400

        # Movement speed
        self.ship_speed = 8

        # Gravity
        self.gravity = 0.7
        self.vertical_velocity = 0

        # Jump settings
        self.jump_strength = -15
        self.on_ground = False

        # Ground position
        self.ground_y = 615

        # Bullet image
        self.bullet_image = Bullet(self).image
        self.bullet_image = pygame.transform.scale(
            self.bullet_image, (150, 150)
        )

        # Bullet settings
        self.bullets = []
        self.bullet_speed = 10

        # Alien settings
        self.alien_speed = 3.0
        self.fleet_direction = -1
        self.fleet_drop_speed = 40

        # Alien group
        self.aliens = pygame.sprite.Group()

        # Create alien
        alien = Alien(self)
        self.aliens.add(alien)

        # Background image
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
            self._update_aliens()
            self.update_screen()

    def check_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:

                # Jump
                if event.key in (pygame.K_w, pygame.K_UP):

                    if self.on_ground:
                        self.vertical_velocity = self.jump_strength
                        self.on_ground = False

                # Shoot
                elif event.key == pygame.K_SPACE:
                    self.fire_bullet()

    def update_ship(self):

        keys = pygame.key.get_pressed()

        # Move right
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.ship.x += self.ship_speed

            self.ship_image = Ship(self).image
            self.ship_image = pygame.transform.scale(self.ship_image, (225, 175))

        # Move left
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.ship.x -= self.ship_speed

            self.ship_image = Ship(self).image
            self.ship_image = pygame.transform.flip(self.ship_image, True, False)
            self.ship_image = pygame.transform.scale(self.ship_image, (225, 175))

        if keys[pygame.K_SPACE] and keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.ship.x -= self.ship_speed
        
                self.ship_attack_image = ShipAttack(self).image
                self.ship_attack_image = pygame.transform.flip(self.ship_attack_image, True, False)
                self.ship_attack_image = pygame.transform.scale(self.ship_attack_image, (225, 175))

                self.bullet_speed = -10

        if keys[pygame.K_SPACE] and keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.ship.x += self.ship_speed

                self.ship_attack_image = ShipAttack(self).image
                self.ship_attack_image = pygame.transform.scale(self.ship_attack_image, (225, 175))

                self.bullet_speed = 10

        # Keep player inside screen
        if self.ship.left < 0:
            self.ship.left = 0

        if self.ship.right > 1200:
            self.ship.right = 1200

        # Apply gravity
        self.vertical_velocity += self.gravity
        self.ship.y += self.vertical_velocity

        # Ground collision
        if self.ship.bottom >= self.ground_y:
            self.ship.bottom = self.ground_y
            self.vertical_velocity = 0
            self.on_ground = True
        else:
            self.on_ground = False

    def fire_bullet(self):

        bullet = self.bullet_image.get_rect(
            midleft=(self.ship.right, self.ship.centery + 12)
        )

        self.bullets.append(bullet)

        # Attack animation
        self.current_ship_image = self.shooting_image
        self.shooting_timer = 10

    def update_bullets(self):

        # Move bullets
        for bullet in self.bullets:
            bullet.x += self.bullet_speed

        # Remove bullets outside screen
        for bullet in self.bullets[:]:
            if bullet.left > 1200:
                self.bullets.remove(bullet)

        # Attack animation timer
        if self.shooting_timer > 0:
            self.shooting_timer -= 1
        else:
            self.current_ship_image = self.ship_image
            
    def _update_aliens(self):

        # Check if aliens reached the edge
        self._check_fleet_edges()

        # Move aliens
        for alien in self.aliens.sprites():
            alien.rect.x += self.alien_speed * self.fleet_direction

    def _check_fleet_edges(self):

        # Check every alien
        for alien in self.aliens.sprites():

            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):

        # Reverse direction
        self.fleet_direction *= -1

    def update_screen(self):

        # Background
        self.screen.blit(self.background_image, (0, 0))

        # Bullets
        for bullet in self.bullets:
            self.screen.blit(self.bullet_image, bullet)

        # Aliens
        self.aliens.draw(self.screen)

        # Player
        self.screen.blit(self.current_ship_image, self.ship)

        pygame.display.flip()

        self.clock.tick(60)


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
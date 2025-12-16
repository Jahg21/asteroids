from circleshape import *
from constants import *
from pygame import *
from logger import *
from random import uniform

class Asteroid(CircleShape):
    def __init__(self, x, y , radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position , self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return None
        log_event("asteroid_split")
        angle_random = uniform(20, 50)
        v1 = self.velocity.rotate(angle_random)
        v2 = self.velocity.rotate(-angle_random)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        child_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        child_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        child_asteroid_1.velocity = v1 * 1.2
        child_asteroid_2.velocity = v2 * 1.2


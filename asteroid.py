import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        self.color = "White"
        pygame.draw.circle(screen,self.color, self.position,self.radius,LINE_WIDTH)

    def update(self,dt) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        randome_angle = random.uniform(20,50)
        velocity_01 = self.velocity.rotate(randome_angle)
        velocity_02 = self.velocity.rotate(-randome_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        split_asteroid_1 = Asteroid(self.position.x, self.position.y,new_radius)
        split_asteroid_1.velocity = velocity_01 * 1.2
        split_asteroid_2 = Asteroid(self.position.x, self.position.y,new_radius)
        split_asteroid_2.velocity = velocity_02 * 1.2

import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen) -> None:
        self.color = "White"
        pygame.draw.circle(screen,self.color, self.position,SHOT_RADIUS, LINE_WIDTH)

    def update(self,dt) -> None:
        self.position += self.velocity * dt
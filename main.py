import pygame
import math

pygame.init()

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
SCREEN_SIZE = (SCREEN_WIDTH,SCREEN_HEIGHT)
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()
running = True

def draw_background(screen: pygame.Surface) -> None:
    pygame.draw.rect(screen, "#00FF00", (0, 600, 1200, 300))
    # pygame.draw.rect(screen, "#FFFFFF", (100, 100, 300, 100))

class Brain:
    def __init__(self, cell: int, conect: int) -> None:
        self.cell = cell
        self.conect = conect
        self.data = []


class Animal:
    def __init__(self, x: float, y:float) -> None:
        self.x = x
        self.y = y
        self.l_rot1 = [0, 0, 0 , 0]
        self.l_rot2 = [0, 0, 0 , 0]
        self.l_pos1 = []
        self.l_pos2 = []

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(screen, "yellow", (self.x, self.y, 200, 100))
        pygame.draw.rect(screen, "#EDF039", (self.x + 160, self.y - 40, 80, 80))
        pygame.draw.line(screen, "black", (self.x + 22, self.y +100), (self.x + 22, self.y + 150), width=5)
        pygame.draw.line(screen, "black", (self.x + 177, self.y + 100), (self.x + 177, self.y + 150), width=5)
        pygame.draw.arc(screen, "black", (self.x + 165, self.y - 10, 70, 30), -math.pi/4*3, -math.pi/4)
        pygame.draw.circle(screen, "black", (self.x + 182, self.y - 10), 2)
        pygame.draw.circle(screen, "black", (self.x + 212, self.y - 10), 2)

testa = Animal(100.0, 200.0)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break

    if not running:
        break

    screen.fill("cyan")

    draw_background(screen)
    testa.draw(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()

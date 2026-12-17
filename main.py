from renderer import *
from grid import Grid
import math
import pygame


# pygame setup
pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()
running = True

maze_grid = Grid(10,5)
renderer = GridRenderer(maze_grid, cell_gap=10)
phase: float = 0.0
font = pygame.font.Font(None)
while running:

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("gray")

    phase = (phase + 0.05) % (2 * math.pi)
    renderer.cell_size = (1 + .025 * math.cos(phase)) * 30




    fps = clock.get_fps()
    fps_text = font.render(f"FPS: {fps:.1f}", True, (0, 0, 0))
    screen.blit(fps_text, (10, screen.get_height() - 25))

    renderer.draw(screen)




    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    clock.tick(60)

pygame.quit()
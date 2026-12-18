from renderer import *
from grid import Grid
import math
import pygame


# pygame setup
pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()
running = True

maze_grid = Grid(25,15)
renderer = GridRenderer(maze_grid,cell_size=20,cell_gap=1, surface=screen)
font = pygame.font.Font(None)

while running:

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("#eee8d5")


    fps = clock.get_fps()
    fps_text = font.render(f"FPS: {fps:.1f}", True, (0, 0, 0))
    screen.blit(fps_text, (10, screen.get_height() - 25))

    renderer.draw_nodes(screen)
    renderer.draw_lines(screen)



    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    clock.tick(60)

pygame.quit()
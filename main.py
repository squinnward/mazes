from renderer import *
from search import *
from grid import Grid

import pygame


# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

maze_grid = Grid(40,20)
renderer = GridRenderer(maze_grid,cell_size=20,cell_gap=5, surface=screen)
font = pygame.font.Font(None)
step_count = 0
root_node: Node = maze_grid.nodes[7][6]
goal_node: Node = maze_grid.nodes[0][0]
bfs_gen = bfs_generator(root_node,goal_node)
searched = []
queue = []
node: Node = None
parents: dict = None
search_finished = False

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


    renderer.draw_nodes_with_search(screen,searched,queue)
    renderer.draw_lines_with_search(screen,parents)
    if search_finished:
        renderer.draw_found_path(screen, bfs(root_node,goal_node))

    step_count += 1
    if step_count % 1 == 0 and search_finished is not True:
        try:
            node, queue, parents = next(bfs_gen)
            searched.append(node)
            
            
        except StopIteration:
            search_finished = True
            print("Iteration finished")

            pass

    
          
    

    

    



    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    clock.tick(60)

pygame.quit()
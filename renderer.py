import pygame
from grid import Grid, Node

class GridRenderer:
    def __init__(self, grid: Grid, cell_size: int = 30, cell_gap: int = 5, surface: pygame.surface=None):
        self.grid = grid
        self.cell_size = cell_size
        self.cell_gap = cell_gap


        self.grid_width = (self.grid.width * self.cell_size) + ((self.grid.width - 1) * self.cell_gap)
        self.grid_height = (self.grid.height * self.cell_size) + ((self.grid.height - 1) * self.cell_gap)

        self.offset_x = (surface.get_width() - self.grid_width) // 2
        self.offset_y = (surface.get_height() - self.grid_height) // 2

        
    def draw_nodes(self, surface: pygame.Surface) -> None:
        for row in self.grid.nodes:
            for node in row:              
                rect = self.node_to_rect(node)
                pygame.draw.rect(surface, "#586e75", rect)
                pygame.draw.rect(surface, "#002b36", rect, 1)


    def draw_lines(self, surface: pygame.Surface) -> None:
        drawn_nodes = []
        for row in self.grid.nodes:
            for node in row:
                rect = self.node_to_rect(node)
                for neighbor in node.neighbors:
                    if neighbor not in drawn_nodes:
                        pygame.draw.line(surface, "#859900", rect.center, self.node_to_rect(neighbor).center,2)      
            drawn_nodes.append(node)

    def node_to_rect(self, node: Node) -> pygame.Rect:
        rect = pygame.Rect(
            self.offset_x + node.x_coord * (self.cell_size + self.cell_gap),
            self.offset_y + node.y_coord * (self.cell_size + self.cell_gap),
            self.cell_size,
            self.cell_size
        )
        return rect
import pygame
from grid import Grid

class GridRenderer:
    def __init__(self, grid: Grid, cell_size: int = 30, cell_gap: int = 5):
        self.grid = grid
        self.cell_size = cell_size
        self.cell_gap = cell_gap

    def draw(self, surface: pygame.Surface):
        grid_width = (self.grid.width * self.cell_size) + ((self.grid.width - 1) * self.cell_gap)
        grid_height = (self.grid.height * self.cell_size) + ((self.grid.height - 1) * self.cell_gap)

        offset_x = (surface.get_width() - grid_width) // 2
        offset_y = (surface.get_height() - grid_height) // 2

        for row in self.grid.nodes:
            for node in row:
                rect = pygame.Rect(
                    offset_x + node.x_coord * (self.cell_size + self.cell_gap),
                    offset_y + node.y_coord * (self.cell_size + self.cell_gap),
                    self.cell_size,
                    self.cell_size
                )


                pygame.draw.rect(surface, "white", rect)
                pygame.draw.rect(surface, "black", rect, 1)
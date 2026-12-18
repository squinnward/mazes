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

    def draw_nodes_with_search(self, surface: pygame.Surface, searched: list[Node], queued: list[Node]) -> None:
        color_unsearched: str = "#073642"
        color_searched: str = "#93a1a1"
        color_queued: str = "#586e75"
        for row in self.grid.nodes:
            for node in row:
                rect = self.node_to_rect(node)
                if node not in searched:
                    pygame.draw.rect(surface, color_unsearched, rect)
                elif node in searched:  
                    pygame.draw.rect(surface, color_searched, rect)
                if node in queued:
                    pygame.draw.rect(surface, color_queued, rect)
                pygame.draw.rect(surface, "#002b36", rect, 1)

    def draw_lines_with_search(self, surface: pygame.Surface, parents: dict[Node,Node|None]) -> None:
        if parents:
            for child, parent in parents.items():                                            
                pygame.draw.line(surface, "#cb4b16", self.node_to_rect(child).center, self.node_to_rect(parent).center,1)

    def draw_found_path(self, surface:pygame.Surface, nodes: list[Node]) -> None:
        for x in range(len(nodes) - 1):
            start = self.node_to_rect(nodes[x]).center
            end = self.node_to_rect(nodes[x+1]).center
            pygame.draw.line(surface, "#000000", start, end,12)
            pygame.draw.line(surface, "#859900", start, end,10)
            
            




    def node_to_rect(self, node: Node) -> pygame.Rect:
        rect = pygame.Rect(
            self.offset_x + node.x_coord * (self.cell_size + self.cell_gap),
            self.offset_y + node.y_coord * (self.cell_size + self.cell_gap),
            self.cell_size,
            self.cell_size
        )
        return rect
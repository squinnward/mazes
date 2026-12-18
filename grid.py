from dataclasses import dataclass, field

@dataclass(eq=False)
class Node:
    x_coord: int
    y_coord: int
    neighbors: dict[Node, int] = field(default_factory=dict)

    def __str__(self):
        return f"({self.x_coord},{self.y_coord})"
    def __repr__(self):
        return f"Node({self.x_coord},{self.y_coord})"


class Grid:
    def __init__(self, width: int, height: int):
        self.nodes: list[list[Node]] = [[Node(x,y) for x in range(width)] for y in range(height)]
        self.width = width
        self.height = height           
        
        for y in range(len(self.nodes)):
            for x in range(len(self.nodes[0])):

                if x + 1 < self.width:
                    self.nodes[y][x].neighbors[self.nodes[y][x+1]] = 1
                    self.nodes[y][x+1].neighbors[self.nodes[y][x]] = 1

                if y + 1 < self.height:
                    self.nodes[y][x].neighbors[self.nodes[y+1][x]] = 1
                    self.nodes[y+1][x].neighbors[self.nodes[y][x]] = 1

    def display(self):
        for x in self.nodes:
            print([y for y in x])


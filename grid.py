from dataclasses import dataclass, field

@dataclass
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
        # Rework this bit, copilot is useless
        # for y in range(len(self.nodes) - 1):
        #     for x in range(len(self.nodes[0]) - 1):

        #         
        #         self.nodes[y][x].neighbors[Node(x + 1,y)] = 1
        #         self.nodes[y][x].neighbors[Node(x,y + 1)] = 1

    def display(self):
        for x in self.nodes:
            print([y for y in x])

testgrid = Grid(10,5)

testgrid.display()
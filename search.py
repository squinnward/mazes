from grid import *
from collections import deque


maze_grid = Grid(10,10)

def bfs(grid: Grid, root: Node, goal: Node) -> list[Node]:
    parents: dict[Node,Node | None] = {root:None}
    queue = deque([root])
    while len(queue) > 0:
        current = queue.pop()
        if current == goal:
            parents["goal"] = current
            return reconstruct_bfs_path(parents, goal)
        for neighbor in current.neighbors:
            if neighbor not in parents:
                parents[neighbor] = current
                queue.appendleft(neighbor)

def reconstruct_bfs_path(parents: dict, target: Node) -> list[Node]:
    current = target
    path = []
    while current is not None:
        path.append(current)
        current = parents[current]
    return path[::-1]

maze_grid.display()
print("------")
print(bfs(maze_grid,maze_grid.nodes[0][0],maze_grid.nodes[9][7]))



#Starting with root node
#add this to "queue to_explore"
#add this as "explored"
#while to_explore is not empty
#   current = dequeue to_explore]
#       if current is goal,
#           return queue
#   if neighbor is not explored:
#       set neighbor.parent to current
#       enqueue neighbor
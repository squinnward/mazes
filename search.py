from grid import *
from collections import deque
import pprint

maze_grid = Grid(400,200)

def bfs(root: Node, goal: Node) -> list[Node]:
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


def bfs_generator(root: Node, goal: Node):
    parents: dict[Node,Node] = {root:root}
    queue = deque([root])
    while len(queue) > 0:
        current = queue.pop()
        yield current, queue, parents
        if current == goal:
            break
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


print(bfs(maze_grid.nodes[7][6],maze_grid.nodes[0][0]))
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
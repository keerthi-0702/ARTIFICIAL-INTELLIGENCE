from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return order


def dfs(graph, node, visited=None):
    if visited is None:
        visited = []
    visited.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

    return visited


# Graph 1: undirected
graph2 = {
    0: [1],
    1: [3],
    2: [1],
    3: [2, 4],
    4: [5],
    5: [7],
    6: [4],
    7: [6]
}

for name, graph, start in [("Graph 1", graph2, 0)]:
    print(name)
    print("BFS:", " -> ".join(map(str, bfs(graph, start))))
    print("DFS:", " -> ".join(map(str, dfs(graph, start))))
    print()
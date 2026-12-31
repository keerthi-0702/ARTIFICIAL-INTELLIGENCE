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
graph1 = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1, 6, 7],
    4: [2],
    5: [2],
    6: [3, 8],
    7: [3, 8],
    8: [6, 7]
}

for name, graph, start in [("Graph 1", graph1, 1)]:
    print(name)
    print("BFS:", " -> ".join(map(str, bfs(graph, start))))
    print("DFS:", " -> ".join(map(str, dfs(graph, start))))
    print()

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

queue = ['A']
visited = []

while queue:
    node = queue.pop(0)

    if node not in visited:
        print(node)
        visited.append(node)

        for neighbour in graph[node]:
            queue.append(neighbour)

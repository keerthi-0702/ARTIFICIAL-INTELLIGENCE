import heapq

def uniform_cost_search(graph, start, goal):
    # priority queue holds (total cost, node, path)
    queue = [(0, start, [start])]
    visited = set()
    order = []

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node in visited:
            continue
        visited.add(node)
        order.append(node)

        if node == goal:
            return cost, path, order

        for neighbour, weight in graph[node].items():
            if neighbour not in visited:
                heapq.heappush(queue, (cost + weight, neighbour, path + [neighbour]))

    return None, [], order


# Graph 1: directed
graph2 = {
    'V1': {'V2': 9, 'V3': 4},
    'V2': {'V1': 9, 'V3': 2, 'V4': 7, 'V5': 3},
    'V3': {'V1': 4, 'V2': 2, 'V4': 1, 'V5': 6},
    'V4': {'V2': 7, 'V3': 1, 'V5': 4, 'V6': 8},
    'V5': {'V2': 3, 'V3': 6, 'V4': 4, 'V6': 2},
    'V6': {'V4': 8, 'V5': 2}
}
for name, graph, start, goal in [("Graph 2", graph2, 'V1', 'V6')]:
    cost, path, order = uniform_cost_search(graph, start, goal)
    print(name)
    print("Visited order:", " -> ".join(order))
    print("Shortest path:", " -> ".join(path))
    print("Total cost:", cost)
    print()
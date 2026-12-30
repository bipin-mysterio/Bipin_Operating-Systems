import heapq


def dijkstra(graph, source):
    """Shortest distances from source. Edge weights must be non-negative."""
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0
    queue = [(0, source)]  # (distance, node)

    while queue:
        dist, node = heapq.heappop(queue)
        if dist > distances[node]:  # outdated queue entry
            continue

        for neighbour, weight in graph[node].items():
            new_dist = dist + weight
            if new_dist < distances[neighbour]:
                distances[neighbour] = new_dist
                previous[neighbour] = node
                heapq.heappush(queue, (new_dist, neighbour))

    return distances, previous


def shortest_path(previous, source, target):
    """Rebuild the path by walking back from target. Empty list if unreachable."""
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()
    return path if path[0] == source else []


if __name__ == "__main__":
    # Undirected weighted graph as an adjacency list
    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"A": 4, "C": 1, "D": 5},
        "C": {"A": 2, "B": 1, "D": 8, "E": 10},
        "D": {"B": 5, "C": 8, "E": 2},
        "E": {"C": 10, "D": 2},
    }
    source = "A"
    distances, previous = dijkstra(graph, source)

    for node in graph:
        path = shortest_path(previous, source, node)
        route = " -> ".join(path) if path else "no path"
        print(f"{source} to {node}: distance = {distances[node]}, path = {route}")
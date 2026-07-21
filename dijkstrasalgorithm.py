import heapq

# Dijkstra's Algorithm
def dijkstra(graph, start):
    n = len(graph)
    distance = [float('inf')] * n
    distance[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distance[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:
            dist = current_distance + weight

            if dist < distance[neighbor]:
                distance[neighbor] = dist
                heapq.heappush(priority_queue, (dist, neighbor))

    return distance


# ---------------- Main Program ----------------

graph = {
    0: [(1, 4), (2, 1)],
    1: [(0, 4), (2, 2), (3, 5)],
    2: [(0, 1), (1, 2), (3, 8), (4, 10)],
    3: [(1, 5), (2, 8), (4, 2), (5, 6)],
    4: [(2, 10), (3, 2), (5, 3)],
    5: [(3, 6), (4, 3)]
}

source = int(input("Enter the source vertex (0-5): "))

distances = dijkstra(graph, source)

print("\nShortest distances from source vertex", source)
for vertex, distance in enumerate(distances):
    print(f"Vertex {vertex} --> Distance = {distance}")

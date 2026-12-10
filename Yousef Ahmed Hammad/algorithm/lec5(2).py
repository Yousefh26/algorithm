import heapq
campus_map = {
    'Server Room': [('Lab 1', 4), ('Lab 2', 3)],
    'Lab 1': [('Server Room', 4), ('Lab 2', 2), ('Hall 1', 7)],
    'Lab 2': [('Server Room', 3), ('Lab 1', 2), ('Hall 1', 5), ('Hall 2', 8)],
    'Hall 1': [('Lab 1', 7), ('Lab 2', 5), ('Hall 2', 2), ('Library', 6)],
    'Hall 2': [('Lab 2', 8), ('Hall 1', 2), ('Library', 3)],
    'Library': [('Hall 1', 6), ('Hall 2', 3)]
}
def dijkstra(graph, start, target):
    d = {building: float('inf') for building in graph}
    d[start] = 0
    previous = {building: None for building in graph}
    pq = [(0, start)]
    while pq:
        current_dist, u = heapq.heappop(pq)
        if current_dist > d[u]:
            continue
        if u == target:
            break
        for v, weight in graph[u]:
            if d[u] + weight < d[v]:
                d[v] = d[u] + weight
                previous[v] = u
                heapq.heappush(pq, (d[v], v))
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = previous[curr]
    path.reverse()
    return d[target], path
distance, shortest_path = dijkstra(campus_map, 'Server Room', 'Library')
print("Shortest Path:", " -> ".join(shortest_path))
print("Distance:", distance)
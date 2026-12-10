import heapq
access_points = {
    'AP1': [('AP2', 4), ('AP3', 3)],
    'AP2': [('AP1', 4), ('AP3', 2), ('AP4', 7)],
    'AP3': [('AP1', 3), ('AP2', 2), ('AP4', 5), ('AP5', 8)],
    'AP4': [('AP2', 7), ('AP3', 5), ('AP5', 2), ('AP6', 6)],
    'AP5': [('AP3', 8), ('AP4', 2), ('AP6', 3)],
    'AP6': [('AP4', 6), ('AP5', 3)]
}
def prim(graph, start):
    visited = set([start])
    edges = [(cost, start, to) for to, cost in graph[start]]
    heapq.heapify(edges)
    backbone = []
    total_cost = 0
    while edges:
        cost, u, v = heapq.heappop(edges)
        if v not in visited:
            visited.add(v)
            backbone.append((u, v, cost))
            total_cost += cost
            for next_node, next_cost in graph[v]:
                if next_node not in visited:
                    heapq.heappush(edges, (next_cost, v, next_node))
    return backbone, total_cost
links, total = prim(access_points, 'AP1')
print("Backbone Links:")
for u, v, w in links:
    print(f"{u} - {v} (cost {w})")
print("Total Cost:", total)
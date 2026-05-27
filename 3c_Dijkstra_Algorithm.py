"""
Practical 3C: Dijkstra's Shortest Path Algorithm
Subject: Artificial Intelligence
Description: Implement Dijkstra's algorithm to find the shortest path
             from a source node to all other nodes in a weighted graph.
"""

# ========================
#    Graph Definition
# ========================

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

# ========================
#  Dijkstra's Algorithm
# ========================

distance = {}

for node in graph:
    distance[node] = 999  # Infinity

start = 'A'
distance[start] = 0

visited = []

while len(visited) < len(graph):

    # Pick unvisited node with minimum distance
    min_node = None

    for node in graph:
        if node not in visited:
            if min_node is None or distance[node] < distance[min_node]:
                min_node = node

    visited.append(min_node)

    # Update distances to neighbours
    for neighbour in graph[min_node]:
        new_distance = distance[min_node] + graph[min_node][neighbour]

        if new_distance < distance[neighbour]:
            distance[neighbour] = new_distance

# ========================
#       Output
# ========================

print("Dijkstra's Algorithm - Shortest Paths")
print("=" * 40)
print(f"Source Node: {start}\n")
print("Shortest Distances:")

for node in distance:
    print(f"  {start} -> {node} : {distance[node]}")

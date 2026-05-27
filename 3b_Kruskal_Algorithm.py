"""
Practical 3B: Kruskal's Algorithm for Minimum Spanning Tree
Subject: Artificial Intelligence
Description: Implement Kruskal's algorithm to find the Minimum Spanning Tree (MST)
             using Union-Find (Disjoint Set) data structure.
"""

# ========================
#    Edge List Definition
# ========================

edges = [
    (1, 2, 2),
    (1, 3, 4),
    (2, 3, 1),
    (2, 4, 7),
    (3, 4, 3)
]

# Sort edges by weight (greedy step)
edges.sort(key=lambda x: x[2])

# ========================
#    Union-Find Functions
# ========================

parent = {}

def find(node):
    if parent[node] == node:
        return node
    return find(parent[node])

def union(a, b):
    x = find(a)
    y = find(b)
    parent[x] = y

# ========================
#    Kruskal's Algorithm
# ========================

# Initialize parent for each node
for edge in edges:
    parent[edge[0]] = edge[0]
    parent[edge[1]] = edge[1]

print("Kruskal's Algorithm - Minimum Spanning Tree")
print("=" * 45)
print("Edges in MST:")

total_weight = 0

for edge in edges:
    u, v, w = edge

    if find(u) != find(v):
        union(u, v)
        print(f"  {u} - {v} : {w}")
        total_weight += w

print(f"\nTotal MST Weight: {total_weight}")

"""
Practical 3A: Prim's Algorithm for Minimum Spanning Tree
Subject: Artificial Intelligence
Description: Implement Prim's algorithm to find the Minimum Spanning Tree (MST)
             of a weighted undirected graph using greedy approach.
"""

# ========================
#  Graph (Adjacency Matrix)
# ========================

graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

nodes = 5

# ========================
#    Prim's Algorithm
# ========================

selected = [False] * nodes
selected[0] = True

print("Prim's Algorithm - Minimum Spanning Tree")
print("=" * 40)
print("Edge  : Weight")

total_weight = 0

for _ in range(nodes - 1):

    minimum = 999
    x = 0
    y = 0

    for i in range(nodes):
        if selected[i]:

            for j in range(nodes):
                if (not selected[j]) and graph[i][j]:

                    if minimum > graph[i][j]:
                        minimum = graph[i][j]
                        x = i
                        y = j

    print(f"  {x} - {y} : {graph[x][y]}")
    total_weight += graph[x][y]
    selected[y] = True

print(f"\nTotal MST Weight: {total_weight}")

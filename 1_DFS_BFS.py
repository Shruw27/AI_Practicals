"""
Practical 1: DFS and BFS Traversal on an Undirected Graph
Subject: Artificial Intelligence
Description: Implement Depth First Search (DFS) and Breadth First Search (BFS)
             traversal algorithms on an undirected graph.
"""

# ========================
#    Graph Definition
# ========================

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['C']
}

# ========================
#    DFS (Recursive)
# ========================

visited = []

def DFS(node):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)

        for i in graph[node]:
            DFS(i)

# ========================
#    BFS (Iterative)
# ========================

def BFS(start):
    visited = []
    queue = []

    visited.append(start)
    queue.append(start)

    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        for i in graph[node]:
            if i not in visited:
                visited.append(i)
                queue.append(i)

# ========================
#         Main
# ========================

if __name__ == "__main__":
    print("Graph:", graph)
    print()

    print("DFS Traversal:")
    DFS('A')

    print("\n\nBFS Traversal:")
    BFS('A')
    print()

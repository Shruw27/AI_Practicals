"""
Practical 2: A* Search Algorithm
Subject: Artificial Intelligence
Description: Implement the A* search algorithm to find the shortest path
             from a start node to a goal node using heuristic values.
"""

# ========================
#    Graph & Heuristics
# ========================

graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 3, 'E': 1},
    'C': {'F': 5},
    'D': {},
    'E': {'G': 2},
    'F': {},
    'G': {}
}

# Heuristic values (estimated cost to goal)
h = {
    'A': 5,
    'B': 4,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 6,
    'G': 0
}

# ========================
#    A* Algorithm
# ========================

def astar(start, goal):

    open_list = [start]
    closed_list = []

    g = {}
    g[start] = 0

    parent = {}
    parent[start] = start

    while open_list:

        # Select node with lowest f(n) = g(n) + h(n)
        n = open_list[0]

        for v in open_list:
            if g[v] + h[v] < g[n] + h[n]:
                n = v

        # If goal is reached, reconstruct path
        if n == goal:
            path = []

            while parent[n] != n:
                path.append(n)
                n = parent[n]

            path.append(start)
            path.reverse()

            print("Path found:", path)
            print("Total cost:", g[goal])
            return

        # Expand neighbours
        for m in graph[n]:

            cost = graph[n][m]

            if m not in open_list and m not in closed_list:
                open_list.append(m)
                parent[m] = n
                g[m] = g[n] + cost

        open_list.remove(n)
        closed_list.append(n)

    print("Path does not exist")

# ========================
#         Main
# ========================

if __name__ == "__main__":
    print("A* Search Algorithm")
    print("Start: A, Goal: G\n")
    astar('A', 'G')

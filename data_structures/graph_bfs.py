"""
graph_bfs.py

Performs Breadth-First Search (BFS) on a graph represented as an adjacency list.
This traversal explores nodes level by level, using a queue.

BFS is useful for:
- Finding the shortest path in unweighted graphs
- Exploring connected components
- Level-order traversal of trees
"""

from collections import defaultdict, deque


class Graph:
    def __init__(self):
        self.adj_list = defaultdict(list)

    def add_edge(self, u, v):
        """
        Adds an undirected edge between node u and node v.

        Args:
            u: First node.
            v: Second node.
        """
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)

    def bfs(self, start):
        """
        Performs BFS starting from the given node.

        Args:
            start: The node to start BFS from.

        Returns:
            List of nodes in the order they are visited.
        """
        visited = set()
        queue = deque([start])
        visited.add(start)
        order = []

        while queue:
            current = queue.popleft()
            order.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order


if __name__ == "__main__":
    # Demo: Create and traverse the graph
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.add_edge("B", "D")
    graph.add_edge("C", "E")
    graph.add_edge("D", "F")
    graph.add_edge("E", "F")

    print("BFS starting from A:", graph.bfs("A"))

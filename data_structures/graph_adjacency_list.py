"""
graph_adjacency_list.py

Represents a graph using an adjacency list.
Includes methods to add edges and perform depth-first (DFS) and breadth-first (BFS) traversals.
"""

from collections import defaultdict, deque


class Graph:
    """
    A simple undirected graph implemented using an adjacency list.
    """

    def __init__(self):
        self.adj_list = defaultdict(list)

    def add_edge(self, u, v):
        """
        Adds an undirected edge between vertex u and vertex v.

        Args:
            u: First vertex.
            v: Second vertex.
        """
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)  # Remove this line for a directed graph

    def dfs(self, start):
        """
        Performs depth-first traversal starting from a given node.

        Args:
            start: Starting node for DFS.

        Returns:
            List of nodes in the order they were visited.
        """
        visited = set()
        result = []

        def dfs_recursive(node):
            visited.add(node)
            result.append(node)
            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    dfs_recursive(neighbor)

        dfs_recursive(start)
        return result

    def bfs(self, start):
        """
        Performs breadth-first traversal starting from a given node.

        Args:
            start: Starting node for BFS.

        Returns:
            List of nodes in the order they were visited.
        """
        visited = set([start])
        result = []
        queue = deque([start])

        while queue:
            node = queue.popleft()
            result.append(node)
            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return result

    def print_graph(self):
        """
        Prints the adjacency list of the graph.
        """
        for node, neighbors in self.adj_list.items():
            print(f"{node}: {neighbors}")


if __name__ == "__main__":
    # Demo usage
    g = Graph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    g.add_edge("D", "E")

    print("Graph Adjacency List:")
    g.print_graph()

    print("\nDFS from A:", g.dfs("A"))
    print("BFS from A:", g.bfs("A"))

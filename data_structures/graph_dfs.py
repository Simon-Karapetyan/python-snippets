"""
graph_dfs.py

Performs Depth-First Search (DFS) on a graph represented as an adjacency list.
DFS explores as far as possible along each branch before backtracking.

Useful for:
- Detecting cycles
- Topological sorting (in DAGs)
- Exploring connected components
"""

from collections import defaultdict


class Graph:
    def __init__(self):
        self.adj_list = defaultdict(list)

    def add_edge(self, u, v):
        """
        Adds an undirected edge between nodes u and v.

        Args:
            u: First node.
            v: Second node.
        """
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)  # Remove for directed graphs

    def dfs(self, start):
        """
        Performs DFS from the starting node.

        Args:
            start: The node to start DFS from.

        Returns:
            List of visited nodes in DFS order.
        """
        visited = set()
        result = []

        def _dfs(node):
            visited.add(node)
            result.append(node)
            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    _dfs(neighbor)

        _dfs(start)
        return result


if __name__ == "__main__":
    # Example usage
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.add_edge("B", "D")
    graph.add_edge("C", "E")
    graph.add_edge("E", "F")

    print("DFS starting from A:", graph.dfs("A"))

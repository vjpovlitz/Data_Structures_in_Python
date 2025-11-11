"""
Depth First Search (DFS) Implementation using Stack
===================================================

DFS is a graph/tree traversal algorithm that explores as far as possible
along each branch before backtracking. It uses a LIFO (Last In First Out)
stack data structure, which can be implemented either:
1. Explicitly using a stack
2. Implicitly using recursion (call stack)
"""

from typing import List, Set, Dict, Optional


class Graph:
    """
    Graph representation using adjacency list.

    An adjacency list stores a dictionary where:
    - Key: vertex/node
    - Value: list of adjacent vertices/nodes
    """

    def __init__(self):
        """Initialize an empty graph."""
        self.adjacency_list: Dict[int, List[int]] = {}

    def add_edge(self, source: int, destination: int, bidirectional: bool = True):
        """
        Add an edge to the graph.

        Args:
            source: Starting vertex
            destination: Ending vertex
            bidirectional: If True, adds edge in both directions (undirected graph)
        """
        # Initialize the adjacency list for source if it doesn't exist
        if source not in self.adjacency_list:
            self.adjacency_list[source] = []

        # Initialize the adjacency list for destination if it doesn't exist
        if destination not in self.adjacency_list:
            self.adjacency_list[destination] = []

        # Add the edge from source to destination
        self.adjacency_list[source].append(destination)

        # If bidirectional (undirected graph), add reverse edge
        if bidirectional:
            self.adjacency_list[destination].append(source)

    def dfs_iterative(self, start_vertex: int) -> List[int]:
        """
        Iterative DFS implementation using an explicit stack.

        This approach uses a stack data structure to keep track of vertices
        to visit. It's the iterative equivalent of the recursive approach.

        Algorithm:
        1. Push start vertex onto stack
        2. While stack is not empty:
           a. Pop a vertex from stack
           b. If not visited, mark as visited and process it
           c. Push all unvisited neighbors onto stack

        Args:
            start_vertex: The vertex to start traversal from

        Returns:
            List of vertices in the order they were visited
        """
        # Stack to keep track of vertices to visit (LIFO order)
        # We use a Python list where append() = push, pop() = pop
        stack = [start_vertex]

        # Set to track visited vertices (prevents cycles/infinite loops)
        visited: Set[int] = set()

        # List to store the order of traversal
        traversal_order: List[int] = []

        # Continue until stack is empty
        while stack:
            # Pop the top vertex from the stack (LIFO - Last In First Out)
            current_vertex = stack.pop()

            # Skip if already visited (important for graphs with cycles)
            if current_vertex in visited:
                continue

            # Mark current vertex as visited
            visited.add(current_vertex)

            # Add to traversal order
            traversal_order.append(current_vertex)

            # Get all neighbors of the current vertex
            neighbors = self.adjacency_list.get(current_vertex, [])

            # Push all unvisited neighbors onto the stack
            # Note: We reverse to maintain left-to-right traversal order
            # (since stack is LIFO, last pushed will be visited first)
            for neighbor in reversed(neighbors):
                if neighbor not in visited:
                    stack.append(neighbor)

        return traversal_order

    def dfs_recursive(self, start_vertex: int) -> List[int]:
        """
        Recursive DFS implementation using implicit call stack.

        This approach uses the function call stack (implicit stack) instead
        of an explicit stack data structure. Each recursive call adds a
        new frame to the call stack.

        Args:
            start_vertex: The vertex to start traversal from

        Returns:
            List of vertices in the order they were visited
        """
        visited: Set[int] = set()
        traversal_order: List[int] = []

        # Helper function that performs the actual recursive DFS
        def dfs_helper(vertex: int):
            """
            Recursive helper function for DFS.

            Args:
                vertex: Current vertex being visited
            """
            # Mark current vertex as visited
            visited.add(vertex)

            # Add to traversal order
            traversal_order.append(vertex)

            # Get all neighbors of the current vertex
            neighbors = self.adjacency_list.get(vertex, [])

            # Recursively visit all unvisited neighbors
            for neighbor in neighbors:
                if neighbor not in visited:
                    # Recursive call - adds new frame to call stack
                    dfs_helper(neighbor)

        # Start the recursive DFS from the start vertex
        dfs_helper(start_vertex)

        return traversal_order

    def dfs_find_path(self, start: int, goal: int) -> Optional[List[int]]:
        """
        Use DFS to find a path between two vertices.

        This demonstrates a practical use of DFS: pathfinding.
        We modify the standard DFS to keep track of the path.

        Args:
            start: Starting vertex
            goal: Target vertex to reach

        Returns:
            List representing the path from start to goal, or None if no path exists
        """
        # Stack stores tuples of (vertex, path_to_vertex)
        stack = [(start, [start])]
        visited: Set[int] = set()

        while stack:
            # Pop current vertex and the path taken to reach it
            current_vertex, path = stack.pop()

            # If we reached the goal, return the path
            if current_vertex == goal:
                return path

            # Skip if already visited
            if current_vertex in visited:
                continue

            # Mark as visited
            visited.add(current_vertex)

            # Explore all neighbors
            neighbors = self.adjacency_list.get(current_vertex, [])

            for neighbor in reversed(neighbors):
                if neighbor not in visited:
                    # Create new path including this neighbor
                    new_path = path + [neighbor]
                    stack.append((neighbor, new_path))

        # No path found
        return None

    def display(self):
        """Display the graph's adjacency list."""
        print("\nGraph Adjacency List:")
        print("-" * 40)
        for vertex, neighbors in sorted(self.adjacency_list.items()):
            print(f"Vertex {vertex}: {neighbors}")
        print("-" * 40)


def demonstrate_dfs():
    """
    Demonstrate DFS with example graphs.
    """
    print("=" * 60)
    print("DEPTH FIRST SEARCH (DFS) DEMONSTRATION")
    print("=" * 60)

    # Example 1: Simple connected graph
    print("\n### Example 1: Simple Connected Graph ###\n")
    print("Creating graph with structure:")
    print("     1")
    print("    / \\")
    print("   2   3")
    print("  / \\   \\")
    print(" 4   5   6")

    graph1 = Graph()
    graph1.add_edge(1, 2)
    graph1.add_edge(1, 3)
    graph1.add_edge(2, 4)
    graph1.add_edge(2, 5)
    graph1.add_edge(3, 6)

    graph1.display()

    # Run iterative DFS
    print("\nIterative DFS (using explicit stack) starting from vertex 1:")
    result_iterative = graph1.dfs_iterative(1)
    print(f"Traversal order: {' -> '.join(map(str, result_iterative))}")

    # Run recursive DFS
    print("\nRecursive DFS (using call stack) starting from vertex 1:")
    result_recursive = graph1.dfs_recursive(1)
    print(f"Traversal order: {' -> '.join(map(str, result_recursive))}")

    # Example 2: Graph with cycles
    print("\n\n### Example 2: Graph with Cycles ###\n")
    print("Creating graph with structure:")
    print("  1 -- 2")
    print("  |    |")
    print("  4 -- 3")

    graph2 = Graph()
    graph2.add_edge(1, 2)
    graph2.add_edge(2, 3)
    graph2.add_edge(3, 4)
    graph2.add_edge(4, 1)

    graph2.display()

    print("\nIterative DFS starting from vertex 1:")
    result = graph2.dfs_iterative(1)
    print(f"Traversal order: {' -> '.join(map(str, result))}")
    print("Note: Even with cycles, DFS visits each vertex only once!")

    # Example 3: Pathfinding
    print("\n\n### Example 3: Finding Path Between Vertices ###\n")
    print("Using the cyclic graph from Example 2")

    start, goal = 1, 3
    path = graph2.dfs_find_path(start, goal)

    if path:
        print(f"\nPath from {start} to {goal}: {' -> '.join(map(str, path))}")
    else:
        print(f"\nNo path found from {start} to {goal}")

    # Example 4: Disconnected graph
    print("\n\n### Example 4: Disconnected Graph ###\n")
    print("Creating graph with two separate components:")
    print("  1 -- 2      5 -- 6")
    print("  |            |")
    print("  3 -- 4      7 -- 8")

    graph3 = Graph()
    # Component 1
    graph3.add_edge(1, 2)
    graph3.add_edge(1, 3)
    graph3.add_edge(3, 4)
    # Component 2
    graph3.add_edge(5, 6)
    graph3.add_edge(5, 7)
    graph3.add_edge(7, 8)

    graph3.display()

    print("\nDFS starting from vertex 1 (only reaches Component 1):")
    result = graph3.dfs_iterative(1)
    print(f"Traversal order: {' -> '.join(map(str, result))}")

    print("\nDFS starting from vertex 5 (only reaches Component 2):")
    result = graph3.dfs_iterative(5)
    print(f"Traversal order: {' -> '.join(map(str, result))}")

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT DFS:")
    print("=" * 60)
    print("1. Uses STACK (LIFO) - explores depth before breadth")
    print("2. Time Complexity: O(V + E) where V=vertices, E=edges")
    print("3. Space Complexity: O(V) for visited set and stack")
    print("4. Applications: pathfinding, cycle detection, topological sort")
    print("5. Can be implemented iteratively (explicit stack) or recursively")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_dfs()

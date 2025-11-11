"""
Practical demonstration of using DFS functions
"""

from dfs_implementation import Graph


def main():
    print("=" * 70)
    print("INTERACTIVE DFS FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Graph Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Graph object...")
    print("\n📝 Command:")
    print("    from dfs_implementation import Graph")
    print("    graph = Graph()")
    print("\n⚙️  Executing...")
    graph = Graph()
    print("✓ Graph created successfully!")

    # ========================================================================
    # STEP 2: Add Edges to Build Graph Structure
    # ========================================================================
    print("\n[STEP 2] Adding edges to create this structure:")
    print("""
          1
         /|\\
        2 3 4
       /|   |\\
      5 6   7 8
    """)

    # Add edges one by one
    print("\n📝 Commands:")
    print("    graph.add_edge(1, 2)")
    print("    graph.add_edge(1, 3)")
    print("    graph.add_edge(1, 4)")
    print("    graph.add_edge(2, 5)")
    print("    graph.add_edge(2, 6)")
    print("    graph.add_edge(4, 7)")
    print("    graph.add_edge(4, 8)")

    print("\n⚙️  Executing...")
    edges = [
        (1, 2), (1, 3), (1, 4),  # From node 1
        (2, 5), (2, 6),           # From node 2
        (4, 7), (4, 8)            # From node 4
    ]

    for source, dest in edges:
        graph.add_edge(source, dest)
        print(f"  ✓ Added edge: {source} -> {dest}")

    # Display the graph structure
    print("\n📝 Command:")
    print("    graph.display()")
    print("\n⚙️  Executing...")
    graph.display()

    # ========================================================================
    # STEP 3: Using dfs_iterative() Function
    # ========================================================================
    print("\n[STEP 3] Calling dfs_iterative() function:")
    print("-" * 70)
    print("Function signature: graph.dfs_iterative(start_vertex)")
    print("Returns: List of vertices in traversal order")
    print("-" * 70)

    start = 1

    print("\n📝 Command:")
    print(f"    result_iterative = graph.dfs_iterative({start})")
    print("\n⚙️  Executing...")

    # Call the function
    result_iterative = graph.dfs_iterative(start)

    print(f"\n✓ Result stored in variable: result_iterative")
    print(f"  Value: {result_iterative}")
    print(f"Traversal path: {' → '.join(map(str, result_iterative))}")

    # Show what happened step by step
    print("\nHow the stack worked (LIFO order):")
    print("  1. Push 1 → Pop 1 (visit) → Push neighbors [4, 3, 2]")
    print("  2. Pop 2 (visit) → Push neighbors [6, 5]")
    print("  3. Pop 5 (visit) → No unvisited neighbors")
    print("  4. Pop 6 (visit) → No unvisited neighbors")
    print("  5. Pop 3 (visit) → No unvisited neighbors")
    print("  6. Pop 4 (visit) → Push neighbors [8, 7]")
    print("  7. Pop 7 (visit) → No unvisited neighbors")
    print("  8. Pop 8 (visit) → Stack empty, done!")

    # ========================================================================
    # STEP 4: Using dfs_recursive() Function
    # ========================================================================
    print("\n[STEP 4] Calling dfs_recursive() function:")
    print("-" * 70)
    print("Function signature: graph.dfs_recursive(start_vertex)")
    print("Returns: List of vertices in traversal order")
    print("-" * 70)

    print("\n📝 Command:")
    print(f"    result_recursive = graph.dfs_recursive({start})")
    print("\n⚙️  Executing...")

    # Call the function
    result_recursive = graph.dfs_recursive(start)

    print(f"\n✓ Result stored in variable: result_recursive")
    print(f"  Value: {result_recursive}")
    print(f"Traversal path: {' → '.join(map(str, result_recursive))}")

    # ========================================================================
    # STEP 5: Using dfs_find_path() Function
    # ========================================================================
    print("\n[STEP 5] Calling dfs_find_path() function:")
    print("-" * 70)
    print("Function signature: graph.dfs_find_path(start, goal)")
    print("Returns: Path from start to goal, or None if no path exists")
    print("-" * 70)

    # Example 1: Path exists
    start, goal = 1, 8

    print("\n📝 Command:")
    print(f"    path = graph.dfs_find_path(start={start}, goal={goal})")
    print("\n⚙️  Executing...")

    path = graph.dfs_find_path(start, goal)

    if path:
        print(f"\n✓ Path found: {' → '.join(map(str, path))}")
        print(f"  Variable 'path' contains: {path}")
    else:
        print("\n✗ No path exists")

    # Example 2: Path to different node
    start, goal = 2, 7

    print("\n📝 Command:")
    print(f"    path = graph.dfs_find_path(start={start}, goal={goal})")
    print("\n⚙️  Executing...")

    path = graph.dfs_find_path(start, goal)

    if path:
        print(f"\n✓ Path found: {' → '.join(map(str, path))}")
        print(f"  Variable 'path' contains: {path}")
    else:
        print("\n✗ No path exists")

    # Example 3: No path exists (disconnected node)
    print("\n[STEP 6] Testing with a disconnected node:")

    print("\n📝 Command:")
    print("    graph.add_edge(99, 100, bidirectional=True)")
    print("\n⚙️  Executing...")

    # Add a disconnected node
    graph.add_edge(99, 100, bidirectional=True)
    print("✓ Added disconnected nodes: 99 ↔ 100")

    start, goal = 1, 99

    print("\n📝 Command:")
    print(f"    path = graph.dfs_find_path(start={start}, goal={goal})")
    print("\n⚙️  Executing...")

    path = graph.dfs_find_path(start, goal)

    if path:
        print(f"\n✓ Path found: {' → '.join(map(str, path))}")
        print(f"  Variable 'path' contains: {path}")
    else:
        print("\n✗ No path exists (nodes are in different components)")
        print(f"  Variable 'path' contains: {path}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE THESE FUNCTIONS:")
    print("=" * 70)
    print("""
1. CREATE GRAPH:
   graph = Graph()

2. ADD EDGES:
   graph.add_edge(1, 2)              # Undirected edge (both directions)
   graph.add_edge(1, 2, bidirectional=False)  # Directed edge (one way)

3. TRAVERSE WITH DFS:
   # Iterative approach (explicit stack)
   visited_nodes = graph.dfs_iterative(start_vertex=1)

   # Recursive approach (call stack)
   visited_nodes = graph.dfs_recursive(start_vertex=1)

4. FIND PATH BETWEEN NODES:
   path = graph.dfs_find_path(start=1, goal=8)
   if path:
       print(f"Path: {path}")
   else:
       print("No path exists")

5. DISPLAY GRAPH STRUCTURE:
   graph.display()
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()

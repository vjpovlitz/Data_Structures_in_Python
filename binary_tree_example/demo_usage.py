"""
Practical demonstration of using Binary Tree and BST functions
"""

from binary_tree_implementation import BinaryTree, BinarySearchTree, TreeNode


def main():
    print("=" * 70)
    print("INTERACTIVE BINARY TREE / BST FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Binary Tree Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Binary Tree object...")
    print("\n📝 Command:")
    print("    from binary_tree_implementation import BinaryTree")
    print("    tree = BinaryTree()")
    print("\n⚙️  Executing...")
    tree = BinaryTree()
    print("✓ Binary Tree created successfully!")
    print(f"  Tree root: {tree.root}")

    # ========================================================================
    # STEP 2: Insert Elements into Binary Tree
    # ========================================================================
    print("\n[STEP 2] Inserting elements into the binary tree:")
    print("\nBinary Tree properties:")
    print("  - Each node has at most 2 children")
    print("  - Level-order insertion fills left to right")

    print("\n📝 Commands:")
    print("    tree.insert_level_order(1)")
    print("    tree.insert_level_order(2)")
    print("    tree.insert_level_order(3)")
    print("    tree.insert_level_order(4)")
    print("    tree.insert_level_order(5)")

    print("\n⚙️  Executing...")
    values = [1, 2, 3, 4, 5]
    for value in values:
        tree.insert_level_order(value)
        print(f"  ✓ Inserted {value}")

    print("\n📝 Command:")
    print("    tree.display()")
    print("\n⚙️  Executing...")
    tree.display()

    # ========================================================================
    # STEP 3: Tree Traversals
    # ========================================================================
    print("\n[STEP 3] Performing tree traversals:")
    print("-" * 70)
    print("Different traversal orders visit nodes in different sequences")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    inorder = tree.inorder_traversal()")
    print("    preorder = tree.preorder_traversal()")
    print("    postorder = tree.postorder_traversal()")
    print("    level_order = tree.level_order_traversal()")
    print("\n⚙️  Executing...")

    inorder = tree.inorder_traversal()
    preorder = tree.preorder_traversal()
    postorder = tree.postorder_traversal()
    level_order = tree.level_order_traversal()

    print(f"\n✓ Inorder (Left-Root-Right):   {inorder}")
    print(f"✓ Preorder (Root-Left-Right):  {preorder}")
    print(f"✓ Postorder (Left-Right-Root): {postorder}")
    print(f"✓ Level-order (BFS):           {level_order}")

    # ========================================================================
    # STEP 4: Tree Height
    # ========================================================================
    print("\n[STEP 4] Calculating tree height:")
    print("-" * 70)
    print("Height = number of edges on longest path from root to leaf")
    print("-" * 70)

    print("\n📝 Command:")
    print("    height = tree.height()")
    print("\n⚙️  Executing...")
    height = tree.height()
    print(f"\n✓ Tree height: {height}")

    # ========================================================================
    # STEP 5: Binary Search Tree
    # ========================================================================
    print("\n[STEP 5] Working with Binary Search Tree (BST):")
    print("-" * 70)
    print("BST Property: left < node < right")
    print("BST maintains sorted order for efficient search")
    print("-" * 70)

    print("\n📝 Command:")
    print("    bst = BinarySearchTree()")
    print("\n⚙️  Executing...")
    bst = BinarySearchTree()
    print("✓ BST created")

    print("\n📝 Commands:")
    print("    bst.insert(50)")
    print("    bst.insert(30)")
    print("    bst.insert(70)")
    print("    bst.insert(20)")
    print("    bst.insert(40)")
    print("\n⚙️  Executing...")
    bst_values = [50, 30, 70, 20, 40]
    for value in bst_values:
        bst.insert(value)
        print(f"  ✓ Inserted {value}")

    print("\n📝 Command:")
    print("    bst.display()")
    print("\n⚙️  Executing...")
    bst.display()

    # ========================================================================
    # STEP 6: BST Search
    # ========================================================================
    print("\n[STEP 6] Searching in BST:")
    print("-" * 70)
    print("BST search is efficient: O(log n) for balanced tree")
    print("-" * 70)

    print("\n📝 Command:")
    print("    found = bst.search(30)")
    print("\n⚙️  Executing...")
    found = bst.search(30)
    print(f"\n✓ Search 30: {'Found' if found else 'Not found'}")

    print("\n📝 Command:")
    print("    found = bst.search(25)")
    print("\n⚙️  Executing...")
    found = bst.search(25)
    print(f"✓ Search 25: {'Found' if found else 'Not found'}")

    print("\n📝 Command:")
    print("    inorder = bst.inorder_traversal()")
    print("\n⚙️  Executing...")
    inorder = bst.inorder_traversal()
    print(f"✓ Inorder traversal (sorted order): {inorder}")

    # ========================================================================
    # STEP 7: BST Deletion
    # ========================================================================
    print("\n[STEP 7] Deleting from BST:")
    print("-" * 70)
    print("BST deletion handles three cases:")
    print("  1. Leaf node: Simply remove")
    print("  2. One child: Replace with child")
    print("  3. Two children: Replace with inorder successor")
    print("-" * 70)

    print("\nCurrent BST:")
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    print("\n📝 Command:")
    print("    bst.delete(20)  # Leaf node")
    print("\n⚙️  Executing...")
    bst.delete(20)
    print("✓ Deleted 20 (leaf node)")
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    print("\n📝 Command:")
    print("    bst.delete(30)  # Node with one child")
    print("\n⚙️  Executing...")
    bst.delete(30)
    print("✓ Deleted 30 (node with one child)")
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    # ========================================================================
    # STEP 8: Practical Example - Expression Tree
    # ========================================================================
    print("\n[STEP 8] Practical Example: Expression Tree")
    print("-" * 70)
    print("Building expression tree for: (3 + 4) * (5 - 2)")
    print("-" * 70)

    print("\n📝 Process:")
    print("    1. Create binary tree")
    print("    2. Build tree structure manually")
    print("    3. Use traversals to get different notations")
    print("\n⚙️  Executing...")

    expr_tree = BinaryTree()
    expr_tree.root = TreeNode('*')
    expr_tree.root.left = TreeNode('+')
    expr_tree.root.right = TreeNode('-')
    expr_tree.root.left.left = TreeNode(3)
    expr_tree.root.left.right = TreeNode(4)
    expr_tree.root.right.left = TreeNode(5)
    expr_tree.root.right.right = TreeNode(2)

    expr_tree.display()

    print("\nTraversals:")
    inorder = expr_tree.inorder_traversal()
    preorder = expr_tree.preorder_traversal()
    postorder = expr_tree.postorder_traversal()

    print(f"  Inorder (infix):   {inorder}")
    print(f"  Preorder (prefix): {preorder}")
    print(f"  Postorder (postfix): {postorder}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE BINARY TREE / BST:")
    print("=" * 70)
    print("""
1. CREATE BINARY TREE:
   tree = BinaryTree()           # General binary tree
   tree.insert_level_order(value) # Insert using level-order

2. CREATE BST:
   bst = BinarySearchTree()      # Binary Search Tree
   bst.insert(value)             # Insert maintaining BST property

3. TREE TRAVERSALS:
   inorder = tree.inorder_traversal()      # Left-Root-Right
   preorder = tree.preorder_traversal()    # Root-Left-Right
   postorder = tree.postorder_traversal()  # Left-Right-Root
   level_order = tree.level_order_traversal() # BFS order

4. BST OPERATIONS:
   found = bst.search(value)     # Search for value (O(log n))
   bst.delete(value)             # Delete value (O(log n))
   inorder = bst.inorder_traversal() # Get sorted order

5. TREE PROPERTIES:
   height = tree.height()        # Calculate tree height

6. DISPLAY:
   tree.display()                # Visual tree representation
   bst.display()                 # Visual BST representation
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()


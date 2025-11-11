"""
Binary Tree and Binary Search Tree (BST) Implementation
=======================================================

A Binary Tree is a tree data structure where each node has at most two children,
referred to as the left child and right child.

A Binary Search Tree (BST) is a binary tree with the property that:
- Left subtree contains nodes with values < node's value
- Right subtree contains nodes with values > node's value
- Both left and right subtrees are also BSTs

Key Operations:
- insert(value): Add a value to the tree
- search(value): Find a value in the tree
- delete(value): Remove a value from the tree
- Traversals: inorder, preorder, postorder, level-order

Common Applications:
- Expression trees
- Decision trees
- Database indexing
- File system hierarchies
- Huffman coding
"""

from typing import Optional, List, Callable
import sys
from pathlib import Path

# Add parent directory to path to import Queue
sys.path.append(str(Path(__file__).parent.parent))
try:
    from queue_example.queue_implementation import Queue
except ImportError:
    # Fallback: simple queue implementation if import fails
    from collections import deque
    class Queue:
        def __init__(self):
            self._items = deque()
        def enqueue(self, item):
            self._items.append(item)
        def dequeue(self):
            return self._items.popleft() if self._items else None
        def is_empty(self):
            return len(self._items) == 0


class TreeNode:
    """
    Node class for binary tree.

    Each node contains:
    - data: The value stored in the node
    - left: Reference to left child
    - right: Reference to right child
    """

    def __init__(self, data: int):
        """
        Initialize a tree node.

        Args:
            data: The value to store in the node
        """
        self.data = data
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None

    def __repr__(self) -> str:
        """String representation of the node."""
        return f"TreeNode({self.data})"


class BinaryTree:
    """
    Binary Tree implementation.

    A binary tree where nodes can be inserted in any position.
    This is a general-purpose binary tree, not necessarily a BST.
    """

    def __init__(self):
        """Initialize an empty binary tree."""
        self.root: Optional[TreeNode] = None

    def insert_level_order(self, data: int) -> None:
        """
        Insert a node using level-order insertion (fills left to right).

        This maintains a complete binary tree structure.

        Args:
            data: The value to insert

        Time Complexity: O(n) where n is number of nodes
        """
        new_node = TreeNode(data)

        if self.root is None:
            self.root = new_node
            return

        # Use queue for level-order traversal
        queue = Queue[TreeNode]()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()

            # Insert as left child if available
            if current.left is None:
                current.left = new_node
                return
            else:
                queue.enqueue(current.left)

            # Insert as right child if available
            if current.right is None:
                current.right = new_node
                return
            else:
                queue.enqueue(current.right)

    def inorder_traversal(self) -> List[int]:
        """
        Perform inorder traversal (Left, Root, Right).

        Returns:
            List of values in inorder sequence

        Time Complexity: O(n)
        """
        result = []

        def inorder_helper(node: Optional[TreeNode]) -> None:
            if node:
                inorder_helper(node.left)
                result.append(node.data)
                inorder_helper(node.right)

        inorder_helper(self.root)
        return result

    def preorder_traversal(self) -> List[int]:
        """
        Perform preorder traversal (Root, Left, Right).

        Returns:
            List of values in preorder sequence

        Time Complexity: O(n)
        """
        result = []

        def preorder_helper(node: Optional[TreeNode]) -> None:
            if node:
                result.append(node.data)
                preorder_helper(node.left)
                preorder_helper(node.right)

        preorder_helper(self.root)
        return result

    def postorder_traversal(self) -> List[int]:
        """
        Perform postorder traversal (Left, Right, Root).

        Returns:
            List of values in postorder sequence

        Time Complexity: O(n)
        """
        result = []

        def postorder_helper(node: Optional[TreeNode]) -> None:
            if node:
                postorder_helper(node.left)
                postorder_helper(node.right)
                result.append(node.data)

        postorder_helper(self.root)
        return result

    def level_order_traversal(self) -> List[int]:
        """
        Perform level-order (breadth-first) traversal.

        Returns:
            List of values in level-order sequence

        Time Complexity: O(n)
        """
        if self.root is None:
            return []

        result = []
        queue = Queue[TreeNode]()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left:
                queue.enqueue(current.left)
            if current.right:
                queue.enqueue(current.right)

        return result

    def height(self) -> int:
        """
        Calculate the height of the tree.

        Returns:
            Height of the tree (number of edges on longest path)

        Time Complexity: O(n)
        """
        def height_helper(node: Optional[TreeNode]) -> int:
            if node is None:
                return -1  # Return -1 for empty tree (0 nodes = -1 height)
            return 1 + max(height_helper(node.left), height_helper(node.right))

        return height_helper(self.root)

    def display(self) -> None:
        """Display the tree structure."""
        if self.root is None:
            print("Tree is empty")
            return

        print("\nBinary Tree Structure:")
        print("-" * 40)
        self._print_tree(self.root, "", True)
        print("-" * 40)

    def _print_tree(self, node: Optional[TreeNode], prefix: str, is_last: bool) -> None:
        """Helper method to print tree structure."""
        if node is None:
            return

        print(prefix + ("└── " if is_last else "├── ") + str(node.data))

        children = []
        if node.left:
            children.append(node.left)
        if node.right:
            children.append(node.right)

        for i, child in enumerate(children):
            is_last_child = i == len(children) - 1
            extension = "    " if is_last else "│   "
            self._print_tree(child, prefix + extension, is_last_child)


class BinarySearchTree:
    """
    Binary Search Tree (BST) implementation.

    Maintains the BST property: left < node < right
    """

    def __init__(self):
        """Initialize an empty BST."""
        self.root: Optional[TreeNode] = None

    def insert(self, data: int) -> None:
        """
        Insert a value into the BST.

        Args:
            data: The value to insert

        Time Complexity: O(h) where h is height, O(log n) for balanced tree
        """
        self.root = self._insert_helper(self.root, data)

    def _insert_helper(self, node: Optional[TreeNode], data: int) -> TreeNode:
        """Recursive helper for insertion."""
        if node is None:
            return TreeNode(data)

        if data < node.data:
            node.left = self._insert_helper(node.left, data)
        elif data > node.data:
            node.right = self._insert_helper(node.right, data)
        # If data == node.data, we don't insert (no duplicates in this implementation)

        return node

    def search(self, data: int) -> bool:
        """
        Search for a value in the BST.

        Args:
            data: The value to search for

        Returns:
            True if value exists, False otherwise

        Time Complexity: O(h) where h is height, O(log n) for balanced tree
        """
        return self._search_helper(self.root, data)

    def _search_helper(self, node: Optional[TreeNode], data: int) -> bool:
        """Recursive helper for search."""
        if node is None:
            return False

        if data == node.data:
            return True
        elif data < node.data:
            return self._search_helper(node.left, data)
        else:
            return self._search_helper(node.right, data)

    def delete(self, data: int) -> None:
        """
        Delete a value from the BST.

        Args:
            data: The value to delete

        Time Complexity: O(h) where h is height, O(log n) for balanced tree
        """
        self.root = self._delete_helper(self.root, data)

    def _delete_helper(self, node: Optional[TreeNode], data: int) -> Optional[TreeNode]:
        """Recursive helper for deletion."""
        if node is None:
            return None

        if data < node.data:
            node.left = self._delete_helper(node.left, data)
        elif data > node.data:
            node.right = self._delete_helper(node.right, data)
        else:
            # Node to delete found
            # Case 1: No child
            if node.left is None and node.right is None:
                return None
            # Case 2: One child
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            # Case 3: Two children - find inorder successor
            else:
                successor = self._find_min(node.right)
                node.data = successor.data
                node.right = self._delete_helper(node.right, successor.data)

        return node

    def _find_min(self, node: TreeNode) -> TreeNode:
        """Find the minimum value node in a subtree."""
        while node.left:
            node = node.left
        return node

    def inorder_traversal(self) -> List[int]:
        """Perform inorder traversal (gives sorted order for BST)."""
        result = []

        def inorder_helper(node: Optional[TreeNode]) -> None:
            if node:
                inorder_helper(node.left)
                result.append(node.data)
                inorder_helper(node.right)

        inorder_helper(self.root)
        return result

    def preorder_traversal(self) -> List[int]:
        """Perform preorder traversal."""
        result = []

        def preorder_helper(node: Optional[TreeNode]) -> None:
            if node:
                result.append(node.data)
                preorder_helper(node.left)
                preorder_helper(node.right)

        preorder_helper(self.root)
        return result

    def postorder_traversal(self) -> List[int]:
        """Perform postorder traversal."""
        result = []

        def postorder_helper(node: Optional[TreeNode]) -> None:
            if node:
                postorder_helper(node.left)
                postorder_helper(node.right)
                result.append(node.data)

        postorder_helper(self.root)
        return result

    def level_order_traversal(self) -> List[int]:
        """Perform level-order traversal."""
        if self.root is None:
            return []

        result = []
        queue = Queue[TreeNode]()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left:
                queue.enqueue(current.left)
            if current.right:
                queue.enqueue(current.right)

        return result

    def height(self) -> int:
        """Calculate the height of the BST."""
        def height_helper(node: Optional[TreeNode]) -> int:
            if node is None:
                return -1
            return 1 + max(height_helper(node.left), height_helper(node.right))

        return height_helper(self.root)

    def display(self) -> None:
        """Display the BST structure."""
        if self.root is None:
            print("BST is empty")
            return

        print("\nBinary Search Tree Structure:")
        print("-" * 40)
        self._print_tree(self.root, "", True)
        print("-" * 40)

    def _print_tree(self, node: Optional[TreeNode], prefix: str, is_last: bool) -> None:
        """Helper method to print tree structure."""
        if node is None:
            return

        print(prefix + ("└── " if is_last else "├── ") + str(node.data))

        children = []
        if node.left:
            children.append(node.left)
        if node.right:
            children.append(node.right)

        for i, child in enumerate(children):
            is_last_child = i == len(children) - 1
            extension = "    " if is_last else "│   "
            self._print_tree(child, prefix + extension, is_last_child)


def demonstrate_binary_tree():
    """
    Demonstrate Binary Tree and BST operations with various examples.
    """
    print("=" * 60)
    print("BINARY TREE AND BST DEMONSTRATION")
    print("=" * 60)

    # Example 1: Binary Tree traversals
    print("\n### Example 1: Binary Tree Traversals ###\n")
    print("Creating binary tree:")
    print("""
          1
         / \\
        2   3
       / \\   \\
      4   5   6
    """)

    tree = BinaryTree()
    for value in [1, 2, 3, 4, 5, 6]:
        tree.insert_level_order(value)

    tree.display()

    print("\nTraversal results:")
    print(f"  Inorder (L-Root-R):   {tree.inorder_traversal()}")
    print(f"  Preorder (Root-L-R):  {tree.preorder_traversal()}")
    print(f"  Postorder (L-R-Root): {tree.postorder_traversal()}")
    print(f"  Level-order (BFS):    {tree.level_order_traversal()}")
    print(f"  Height: {tree.height()}")

    # Example 2: BST operations
    print("\n\n### Example 2: Binary Search Tree Operations ###\n")
    print("Creating BST by inserting: 50, 30, 70, 20, 40, 60, 80")

    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for value in values:
        bst.insert(value)

    bst.display()

    print("\nBST Properties:")
    print(f"  Inorder traversal (sorted order): {bst.inorder_traversal()}")
    print(f"  Height: {bst.height()}")

    # Example 3: BST search
    print("\n\n### Example 3: BST Search Operations ###\n")
    search_values = [30, 25, 70, 100]
    for value in search_values:
        found = bst.search(value)
        status = "✓ Found" if found else "✗ Not found"
        print(f"  Search {value}: {status}")

    # Example 4: BST deletion
    print("\n\n### Example 4: BST Deletion Operations ###\n")
    print("Original BST:")
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    print("\nDeleting 20 (leaf node):")
    bst.delete(20)
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    print("\nDeleting 30 (node with one child):")
    bst.delete(30)
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    print("\nDeleting 50 (node with two children):")
    bst.delete(50)
    bst.display()
    print(f"Inorder: {bst.inorder_traversal()}")

    # Example 5: Expression tree
    print("\n\n### Example 5: Expression Tree ###\n")
    print("Building expression tree for: (3 + 4) * (5 - 2)")
    print("""
          *
         / \\
        +   -
       / \\ / \\
       3 4 5 2
    """)

    expr_tree = BinaryTree()
    # Build tree manually for expression
    expr_tree.root = TreeNode('*')
    expr_tree.root.left = TreeNode('+')
    expr_tree.root.right = TreeNode('-')
    expr_tree.root.left.left = TreeNode(3)
    expr_tree.root.left.right = TreeNode(4)
    expr_tree.root.right.left = TreeNode(5)
    expr_tree.root.right.right = TreeNode(2)

    expr_tree.display()

    print("\nTraversals:")
    print(f"  Inorder (infix):   {expr_tree.inorder_traversal()}")
    print(f"  Preorder (prefix): {expr_tree.preorder_traversal()}")
    print(f"  Postorder (postfix): {expr_tree.postorder_traversal()}")

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT BINARY TREES:")
    print("=" * 60)
    print("1. Binary Tree: Each node has at most 2 children")
    print("2. BST Property: left < node < right")
    print("3. Traversals: inorder, preorder, postorder, level-order")
    print("4. BST Search/Insert/Delete: O(h) where h is height")
    print("5. Balanced BST: O(log n) operations")
    print("6. Applications: expression trees, database indexing, decision trees")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_binary_tree()


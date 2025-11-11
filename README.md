# Data Structures and Algorithms Collection

A comprehensive collection of fundamental data structures and algorithms implemented in Python, with detailed explanations, examples, and interactive demonstrations.

## Table of Contents

- [Overview](#overview)
- [Data Structures](#data-structures)
- [Getting Started](#getting-started)
- [Structure](#structure)
- [Features](#features)
- [Data Structure Details](#data-structure-details)
- [Usage Examples](#usage-examples)
- [Contributing](#contributing)
- [License](#license)

## Overview

This repository contains well-documented implementations of essential data structures and algorithms, each with:
- **Comprehensive implementation** with detailed comments
- **Interactive demo files** showing step-by-step usage
- **Multiple practical examples** demonstrating real-world applications
- **Time and space complexity analysis**

Perfect for learning, teaching, or reference purposes!

## Data Structures

### Core Data Structures

1. **Stack** (`stack_example/`)
   - LIFO (Last In First Out) operations
   - Applications: Expression evaluation, undo/redo, backtracking

2. **Queue** (`queue_example/`)
   - FIFO (First In First Out) operations
   - Includes Circular Queue implementation
   - Applications: BFS, task scheduling, message queues

3. **Priority Queue / Heap** (`priority_queue_example/`)
   - Min-Heap and Max-Heap implementations
   - Priority Queue with custom priorities
   - Applications: Dijkstra's algorithm, task scheduling, heap sort

### Advanced Data Structures

4. **Binary Tree / BST** (`binary_tree_example/`)
   - Binary Tree with level-order insertion
   - Binary Search Tree (BST) with search, insert, delete
   - Tree traversals: inorder, preorder, postorder, level-order
   - Applications: Expression trees, database indexing

5. **Linked List** (`linked_list_example/`)
   - Singly Linked List
   - Doubly Linked List
   - Applications: Dynamic memory, stacks, queues, browser history

6. **Hash Table** (`hash_table_example/`)
   - Hash Table with chaining collision resolution
   - Hash Set implementation
   - Applications: Caching, databases, symbol tables

### Graph Algorithms

7. **DFS (Depth-First Search)** (`dfs_stack_example/`)
   - Iterative DFS using explicit stack
   - Recursive DFS using call stack
   - Pathfinding between vertices
   - Applications: Graph traversal, cycle detection, topological sort

## Getting Started

### Prerequisites

- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Navigate to any data structure folder:
```bash
cd stack_example
```

3. Run the implementation file to see demonstrations:
```bash
python stack_implementation.py
```

4. Or run the interactive demo:
```bash
python demo_usage.py
```

## Structure

Each data structure follows a consistent structure:

```
data_structure_example/
├── data_structure_implementation.py  # Main implementation with examples
└── demo_usage.py                     # Interactive step-by-step demo
```

For example:
```
stack_example/
├── stack_implementation.py
└── demo_usage.py
```

## Features

- **Well-Commented Code**: Every function includes detailed docstrings explaining purpose, parameters, return values, and time complexity
- **Type Hints**: Full type annotations using Python's typing module for better code clarity
- **Multiple Examples**: Each implementation includes 4-6 practical examples
- **Interactive Demos**: Step-by-step interactive demonstrations showing how to use each data structure
- **Visual Representations**: Tree structures and linked lists display in readable format
- **Complexity Analysis**: Time and space complexity documented for all operations
- **Practical Applications**: Real-world use cases demonstrated (e.g., browser history, task scheduling, word frequency counting)

## Data Structure Details

### Stack

**Operations:**
- `push(item)` - O(1)
- `pop()` - O(1)
- `peek()` - O(1)
- `is_empty()` - O(1)
- `size()` - O(1)

**Examples included:**
- String reversal
- Balanced parentheses checker
- Postfix expression evaluation
- Undo operation simulation

### Queue

**Operations:**
- `enqueue(item)` - O(1)
- `dequeue()` - O(1)
- `front()` - O(1)
- `rear()` - O(1)
- `is_empty()` - O(1)

**Examples included:**
- Task scheduling simulation
- Level-order traversal
- Message queue system
- Circular queue demonstration

### Priority Queue / Heap

**Operations:**
- `insert(item)` - O(log n)
- `extract_min()` / `extract_max()` - O(log n)
- `peek()` - O(1)
- `build_heap(array)` - O(n)

**Examples included:**
- Task scheduler with priorities
- Heap sort algorithm
- Dijkstra's algorithm simulation
- Building heap from array

### Binary Tree / BST

**Operations:**
- `insert(value)` - O(log n) for BST, O(n) for level-order
- `search(value)` - O(log n) for BST
- `delete(value)` - O(log n) for BST
- Traversals - O(n)

**Examples included:**
- All four traversal types
- BST search and deletion
- Expression tree representation
- Tree height calculation

### Linked List

**Operations:**
- `insert_at_beginning()` - O(1)
- `insert_at_end()` - O(n) for singly, O(1) for doubly
- `delete()` - O(n)
- `search()` - O(n)
- `reverse()` - O(n)

**Examples included:**
- Basic CRUD operations
- List reversal
- Browser history simulation
- Polynomial representation

### Hash Table

**Operations:**
- `insert(key, value)` - O(1) average
- `get(key)` - O(1) average
- `delete(key)` - O(1) average
- `contains(key)` - O(1) average

**Examples included:**
- Basic hash table operations
- Word frequency counter
- Cache simulation
- Hash set operations

### DFS (Depth-First Search)

**Operations:**
- `dfs_iterative(start)` - O(V + E)
- `dfs_recursive(start)` - O(V + E)
- `dfs_find_path(start, goal)` - O(V + E)

**Examples included:**
- Graph traversal
- Pathfinding
- Cycle detection
- Disconnected graph handling

## Usage Examples

### Stack Example

```python
from stack_example.stack_implementation import Stack

# Create a stack
stack = Stack[int]()

# Push elements
stack.push(10)
stack.push(20)
stack.push(30)

# Pop elements (LIFO order)
while not stack.is_empty():
    print(stack.pop())  # Output: 30, 20, 10
```

### Queue Example

```python
from queue_example.queue_implementation import Queue

# Create a queue
queue = Queue[str]()

# Enqueue elements
queue.enqueue("Task 1")
queue.enqueue("Task 2")
queue.enqueue("Task 3")

# Dequeue elements (FIFO order)
while not queue.is_empty():
    print(queue.dequeue())  # Output: Task 1, Task 2, Task 3
```

### BST Example

```python
from binary_tree_example.binary_tree_implementation import BinarySearchTree

# Create a BST
bst = BinarySearchTree()

# Insert values
bst.insert(50)
bst.insert(30)
bst.insert(70)
bst.insert(20)

# Search
found = bst.search(30)  # Returns True

# Get sorted order (inorder traversal)
sorted_values = bst.inorder_traversal()  # [20, 30, 50, 70]
```

### Hash Table Example

```python
from hash_table_example.hash_table_implementation import HashTable

# Create a hash table
ht = HashTable[str, int]()

# Insert key-value pairs
ht.insert("apple", 5)
ht.insert("banana", 3)

# Retrieve values
count = ht.get("apple")  # Returns 5

# Check existence
exists = ht.contains("banana")  # Returns True
```

## Learning Path

Recommended order for learning:

1. **Start with basics:**
   - Stack
   - Queue
   - Linked List

2. **Move to trees:**
   - Binary Tree / BST

3. **Advanced structures:**
   - Priority Queue / Heap
   - Hash Table

4. **Graph algorithms:**
   - DFS

## Running Examples

Each data structure includes two ways to see it in action:

### Method 1: Run Implementation File
Shows comprehensive examples with multiple use cases:
```bash
python stack_example/stack_implementation.py
```

### Method 2: Run Interactive Demo
Shows step-by-step interactive usage:
```bash
python stack_example/demo_usage.py
```

## Complexity Summary

| Data Structure | Insert | Delete | Search | Access |
|---------------|--------|--------|--------|--------|
| Stack | O(1) | O(1) | O(n) | O(1)* |
| Queue | O(1) | O(1) | O(n) | O(1)* |
| Priority Queue | O(log n) | O(log n) | O(n) | O(1)* |
| BST | O(log n) | O(log n) | O(log n) | O(log n) |
| Linked List | O(1)** | O(n) | O(n) | O(n) |
| Hash Table | O(1) | O(1) | O(1) | O(1) |

\* Access to top/front element only  
\** Insert at beginning for linked list

## Contributing

Contributions are welcome! Feel free to:
- Add new data structures
- Improve existing implementations
- Add more examples
- Fix bugs or improve documentation
- Suggest improvements

## License

This project is open source and available for educational purposes.

## Acknowledgments

This collection is designed for learning and teaching data structures and algorithms. Each implementation includes detailed explanations to help understand the concepts better.

---

**Happy Learning!**

For questions or suggestions, please open an issue or submit a pull request.


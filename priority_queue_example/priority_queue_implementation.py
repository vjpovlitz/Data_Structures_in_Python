"""
Priority Queue / Heap Data Structure Implementation
===================================================

A Priority Queue is an abstract data type where each element has a priority.
Elements with higher (or lower) priority are served before elements with
lower (or higher) priority.

A Heap is a complete binary tree that satisfies the heap property:
- Min-Heap: Parent <= Children (root is minimum)
- Max-Heap: Parent >= Children (root is maximum)

Key Operations:
- insert(item, priority): Add element with priority
- extract_min() / extract_max(): Remove and return highest priority element
- peek(): View highest priority element without removing
- is_empty(): Check if priority queue is empty
- size(): Get the number of elements

Common Applications:
- Dijkstra's shortest path algorithm
- Prim's minimum spanning tree
- Task scheduling (OS process scheduling)
- A* pathfinding algorithm
- Huffman encoding
- Event-driven simulation
"""

from typing import Generic, TypeVar, Optional, List, Tuple, Callable
import math

T = TypeVar('T')


class MinHeap(Generic[T]):
    """
    Min-Heap implementation using a list-based binary tree.

    A min-heap maintains the property that the parent is always less than
    or equal to its children. The root contains the minimum element.

    Array representation:
    - Parent at index i
    - Left child at index 2*i + 1
    - Right child at index 2*i + 2
    """

    def __init__(self, items: Optional[List[T]] = None):
        """
        Initialize a min-heap.

        Args:
            items: Optional list of items to heapify
        """
        self._heap: List[T] = []
        if items:
            self._heap = items.copy()
            self._heapify()

    def _parent(self, index: int) -> int:
        """Get the parent index of a given index."""
        return (index - 1) // 2

    def _left_child(self, index: int) -> int:
        """Get the left child index of a given index."""
        return 2 * index + 1

    def _right_child(self, index: int) -> int:
        """Get the right child index of a given index."""
        return 2 * index + 2

    def _has_parent(self, index: int) -> bool:
        """Check if node at index has a parent."""
        return self._parent(index) >= 0

    def _has_left_child(self, index: int) -> bool:
        """Check if node at index has a left child."""
        return self._left_child(index) < len(self._heap)

    def _has_right_child(self, index: int) -> bool:
        """Check if node at index has a right child."""
        return self._right_child(index) < len(self._heap)

    def _swap(self, i: int, j: int) -> None:
        """Swap elements at indices i and j."""
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]

    def _heapify_up(self, index: int) -> None:
        """
        Move element up the heap to maintain heap property.

        Time Complexity: O(log n)
        """
        while self._has_parent(index) and self._heap[index] < self._heap[self._parent(index)]:
            parent_idx = self._parent(index)
            self._swap(index, parent_idx)
            index = parent_idx

    def _heapify_down(self, index: int) -> None:
        """
        Move element down the heap to maintain heap property.

        Time Complexity: O(log n)
        """
        while self._has_left_child(index):
            # Find the smaller child
            smaller_child_idx = self._left_child(index)
            if self._has_right_child(index):
                if self._heap[self._right_child(index)] < self._heap[smaller_child_idx]:
                    smaller_child_idx = self._right_child(index)

            # If current element is smaller than both children, we're done
            if self._heap[index] < self._heap[smaller_child_idx]:
                break

            # Otherwise, swap with smaller child
            self._swap(index, smaller_child_idx)
            index = smaller_child_idx

    def _heapify(self) -> None:
        """
        Build a heap from an unordered array.

        Time Complexity: O(n) - more efficient than inserting n elements
        """
        # Start from the last non-leaf node and heapify down
        # Last non-leaf node is at index (n-2)//2
        start_idx = (len(self._heap) - 2) // 2
        for i in range(start_idx, -1, -1):
            self._heapify_down(i)

    def insert(self, item: T) -> None:
        """
        Insert an element into the heap.

        Args:
            item: The element to insert

        Time Complexity: O(log n)
        """
        self._heap.append(item)
        self._heapify_up(len(self._heap) - 1)

    def extract_min(self) -> Optional[T]:
        """
        Remove and return the minimum element.

        Returns:
            The minimum element if heap is not empty, None otherwise

        Time Complexity: O(log n)
        """
        if self.is_empty():
            return None

        if len(self._heap) == 1:
            return self._heap.pop()

        # Swap root with last element
        min_item = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._heapify_down(0)

        return min_item

    def peek(self) -> Optional[T]:
        """
        View the minimum element without removing it.

        Returns:
            The minimum element if heap is not empty, None otherwise

        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        return self._heap[0]

    def is_empty(self) -> bool:
        """Check if the heap is empty."""
        return len(self._heap) == 0

    def size(self) -> int:
        """Get the number of elements in the heap."""
        return len(self._heap)

    def display(self) -> None:
        """Display the heap as a tree structure."""
        if self.is_empty():
            print("Heap is empty")
            return

        print("\nHeap (tree representation):")
        print("-" * 40)
        self._print_tree(0, "", True)
        print("-" * 40)
        print(f"Array: {self._heap}")
        print(f"Size: {self.size()}, Min: {self.peek()}")

    def _print_tree(self, index: int, prefix: str, is_last: bool) -> None:
        """Helper method to print tree structure."""
        if index >= len(self._heap):
            return

        print(prefix + ("└── " if is_last else "├── ") + str(self._heap[index]))

        children = []
        if self._has_left_child(index):
            children.append(self._left_child(index))
        if self._has_right_child(index):
            children.append(self._right_child(index))

        for i, child_idx in enumerate(children):
            is_last_child = i == len(children) - 1
            extension = "    " if is_last else "│   "
            self._print_tree(child_idx, prefix + extension, is_last_child)


class MaxHeap(Generic[T]):
    """
    Max-Heap implementation using a list-based binary tree.

    A max-heap maintains the property that the parent is always greater than
    or equal to its children. The root contains the maximum element.
    """

    def __init__(self, items: Optional[List[T]] = None):
        """Initialize a max-heap."""
        self._heap: List[T] = []
        if items:
            self._heap = items.copy()
            self._heapify()

    def _parent(self, index: int) -> int:
        return (index - 1) // 2

    def _left_child(self, index: int) -> int:
        return 2 * index + 1

    def _right_child(self, index: int) -> int:
        return 2 * index + 2

    def _has_parent(self, index: int) -> bool:
        return self._parent(index) >= 0

    def _has_left_child(self, index: int) -> bool:
        return self._left_child(index) < len(self._heap)

    def _has_right_child(self, index: int) -> bool:
        return self._right_child(index) < len(self._heap)

    def _swap(self, i: int, j: int) -> None:
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]

    def _heapify_up(self, index: int) -> None:
        """Move element up to maintain max-heap property."""
        while self._has_parent(index) and self._heap[index] > self._heap[self._parent(index)]:
            parent_idx = self._parent(index)
            self._swap(index, parent_idx)
            index = parent_idx

    def _heapify_down(self, index: int) -> None:
        """Move element down to maintain max-heap property."""
        while self._has_left_child(index):
            larger_child_idx = self._left_child(index)
            if self._has_right_child(index):
                if self._heap[self._right_child(index)] > self._heap[larger_child_idx]:
                    larger_child_idx = self._right_child(index)

            if self._heap[index] > self._heap[larger_child_idx]:
                break

            self._swap(index, larger_child_idx)
            index = larger_child_idx

    def _heapify(self) -> None:
        """Build a max-heap from an unordered array."""
        start_idx = (len(self._heap) - 2) // 2
        for i in range(start_idx, -1, -1):
            self._heapify_down(i)

    def insert(self, item: T) -> None:
        """Insert an element into the max-heap."""
        self._heap.append(item)
        self._heapify_up(len(self._heap) - 1)

    def extract_max(self) -> Optional[T]:
        """Remove and return the maximum element."""
        if self.is_empty():
            return None

        if len(self._heap) == 1:
            return self._heap.pop()

        max_item = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._heapify_down(0)

        return max_item

    def peek(self) -> Optional[T]:
        """View the maximum element without removing it."""
        if self.is_empty():
            return None
        return self._heap[0]

    def is_empty(self) -> bool:
        """Check if the heap is empty."""
        return len(self._heap) == 0

    def size(self) -> int:
        """Get the number of elements in the heap."""
        return len(self._heap)


class PriorityQueue(Generic[T]):
    """
    Priority Queue implementation using a min-heap.

    Elements are stored as (priority, item) tuples where lower priority
    values indicate higher priority (like Dijkstra's algorithm).
    """

    def __init__(self):
        """Initialize an empty priority queue."""
        self._heap: MinHeap[Tuple[int, T]] = MinHeap()

    def insert(self, item: T, priority: int) -> None:
        """
        Insert an element with a given priority.

        Args:
            item: The element to insert
            priority: Priority value (lower = higher priority)

        Time Complexity: O(log n)
        """
        self._heap.insert((priority, item))

    def extract_min(self) -> Optional[T]:
        """
        Remove and return the element with highest priority (lowest priority value).

        Returns:
            The highest priority element, or None if queue is empty

        Time Complexity: O(log n)
        """
        result = self._heap.extract_min()
        return result[1] if result else None

    def peek(self) -> Optional[T]:
        """
        View the highest priority element without removing it.

        Returns:
            The highest priority element, or None if queue is empty

        Time Complexity: O(1)
        """
        result = self._heap.peek()
        return result[1] if result else None

    def peek_priority(self) -> Optional[int]:
        """Get the priority of the highest priority element."""
        result = self._heap.peek()
        return result[0] if result else None

    def is_empty(self) -> bool:
        """Check if the priority queue is empty."""
        return self._heap.is_empty()

    def size(self) -> int:
        """Get the number of elements in the priority queue."""
        return self._heap.size()

    def display(self) -> None:
        """Display the priority queue contents."""
        if self.is_empty():
            print("Priority Queue is empty")
            return

        print("\nPriority Queue (priority -> item):")
        print("-" * 40)
        # Create a copy to display without modifying
        temp_heap = MinHeap(self._heap._heap.copy())
        items = []
        while not temp_heap.is_empty():
            priority, item = temp_heap.extract_min()
            items.append(f"{priority} -> {item}")
        print("\n".join(f"  {item}" for item in items))
        print("-" * 40)
        print(f"Size: {self.size()}")


def demonstrate_priority_queue():
    """
    Demonstrate Priority Queue and Heap operations with various examples.
    """
    print("=" * 60)
    print("PRIORITY QUEUE / HEAP DEMONSTRATION")
    print("=" * 60)

    # Example 1: Min-Heap basic operations
    print("\n### Example 1: Min-Heap Basic Operations ###\n")
    print("Creating an empty min-heap...")
    min_heap = MinHeap[int]()
    print(f"Heap is empty: {min_heap.is_empty()}")

    print("\nInserting elements: 30, 10, 50, 20, 40")
    values = [30, 10, 50, 20, 40]
    for value in values:
        min_heap.insert(value)
        print(f"  Inserted {value}, min is now: {min_heap.peek()}")

    min_heap.display()

    print("\nExtracting minimum elements:")
    while not min_heap.is_empty():
        min_val = min_heap.extract_min()
        print(f"  Extracted: {min_val}, Next min: {min_heap.peek()}")

    # Example 2: Max-Heap basic operations
    print("\n\n### Example 2: Max-Heap Basic Operations ###\n")
    print("Creating a max-heap...")
    max_heap = MaxHeap[int]()
    
    print("\nInserting elements: 30, 10, 50, 20, 40")
    for value in [30, 10, 50, 20, 40]:
        max_heap.insert(value)
        print(f"  Inserted {value}, max is now: {max_heap.peek()}")

    print(f"\nMax-heap array: {max_heap._heap}")
    print(f"Size: {max_heap.size()}, Max: {max_heap.peek()}")

    print("\nExtracting maximum elements:")
    while not max_heap.is_empty():
        max_val = max_heap.extract_max()
        print(f"  Extracted: {max_val}, Next max: {max_heap.peek()}")

    # Example 3: Priority Queue - Task scheduling
    print("\n\n### Example 3: Priority Queue - Task Scheduling ###\n")
    print("Simulating OS process scheduler with priorities:")
    print("(Lower priority number = higher priority)")
    
    scheduler = PriorityQueue[str]()
    
    # Add processes with priorities
    processes = [
        ("Process A", 5),
        ("Process B", 1),  # Highest priority
        ("Process C", 3),
        ("Process D", 2),
        ("Process E", 4)
    ]
    
    print("\nAdding processes to scheduler:")
    for process, priority in processes:
        scheduler.insert(process, priority)
        print(f"  ✓ Added {process} with priority {priority}")
    
    scheduler.display()
    
    print("\nExecuting processes (highest priority first):")
    while not scheduler.is_empty():
        process = scheduler.extract_min()
        print(f"  🖥️  Executing: {process}")

    # Example 4: Heap sort
    print("\n\n### Example 4: Heap Sort Algorithm ###\n")
    print("Using min-heap to sort an array:")
    
    unsorted = [64, 34, 25, 12, 22, 11, 90]
    print(f"Unsorted array: {unsorted}")
    
    # Build heap from array
    heap = MinHeap(unsorted.copy())
    print(f"Heap array: {heap._heap}")
    
    # Extract all elements (they come out in sorted order)
    sorted_array = []
    while not heap.is_empty():
        sorted_array.append(heap.extract_min())
    
    print(f"Sorted array: {sorted_array}")

    # Example 5: Priority Queue - Dijkstra's simulation
    print("\n\n### Example 5: Priority Queue - Shortest Path Simulation ###\n")
    print("Simulating Dijkstra's algorithm with priority queue:")
    print("(Priority = distance from source)")
    
    pq = PriorityQueue[str]()
    
    # Simulate finding shortest paths
    distances = [
        ("A", 0),    # Source node
        ("B", 4),
        ("C", 2),
        ("D", 7),
        ("E", 1)
    ]
    
    print("\nAdding nodes with distances:")
    for node, distance in distances:
        pq.insert(node, distance)
        print(f"  ✓ Added node {node} with distance {distance}")
    
    print("\nProcessing nodes (closest first):")
    while not pq.is_empty():
        node = pq.extract_min()
        print(f"  📍 Visiting node: {node}")

    # Example 6: Building heap from array
    print("\n\n### Example 6: Building Heap from Array ###\n")
    print("Creating heap from existing array (more efficient):")
    
    array = [9, 4, 7, 1, -2, 6, 5]
    print(f"Original array: {array}")
    
    heap_from_array = MinHeap(array)
    print(f"Heap array: {heap_from_array._heap}")
    heap_from_array.display()

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT PRIORITY QUEUES / HEAPS:")
    print("=" * 60)
    print("1. Min-Heap: Parent <= Children (root is minimum)")
    print("2. Max-Heap: Parent >= Children (root is maximum)")
    print("3. Complete binary tree stored in array")
    print("4. Insert: O(log n), Extract: O(log n), Peek: O(1)")
    print("5. Build heap from array: O(n) - more efficient than n inserts")
    print("6. Applications: Dijkstra's, Prim's, task scheduling, heap sort")
    print("7. Priority Queue uses heap internally for efficient operations")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_priority_queue()


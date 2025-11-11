"""
Queue Data Structure Implementation
===================================

A Queue is a linear data structure that follows the FIFO (First In First Out)
principle. Elements are added at the "rear" (enqueue) and removed from the
"front" (dequeue), like people waiting in a line.

Key Operations:
- enqueue(item): Add an element to the rear
- dequeue(): Remove and return the front element
- front(): View the front element without removing it
- rear(): View the rear element without removing it
- is_empty(): Check if queue is empty
- size(): Get the number of elements

Common Applications:
- BFS (Breadth-First Search) graph traversal
- Task scheduling (CPU scheduling, printer queue)
- Message queues in distributed systems
- Level-order tree traversal
- Buffer management
"""

from typing import Generic, TypeVar, Optional, List
from collections import deque

T = TypeVar('T')


class Queue(Generic[T]):
    """
    Queue implementation using Python's deque (double-ended queue).

    Using deque provides efficient O(1) operations for both ends.
    We use:
    - append() to add to rear (enqueue)
    - popleft() to remove from front (dequeue)

    Alternative implementations:
    1. Using list: O(1) enqueue, O(n) dequeue (inefficient)
    2. Using deque: O(1) for both (efficient) - what we use here
    3. Using linked list: O(1) for both (also efficient)
    """

    def __init__(self):
        """Initialize an empty queue."""
        # Using deque for efficient O(1) operations on both ends
        # - append() adds to rear (right end)
        # - popleft() removes from front (left end)
        self._items: deque = deque()

    def enqueue(self, item: T) -> None:
        """
        Add an element to the rear of the queue.

        Args:
            item: The element to add to the queue

        Time Complexity: O(1) - constant time
        """
        self._items.append(item)

    def dequeue(self) -> Optional[T]:
        """
        Remove and return the front element from the queue.

        Returns:
            The front element if queue is not empty, None otherwise

        Time Complexity: O(1) - constant time
        """
        if self.is_empty():
            return None
        return self._items.popleft()

    def front(self) -> Optional[T]:
        """
        View the front element without removing it.

        Returns:
            The front element if queue is not empty, None otherwise

        Time Complexity: O(1) - constant time
        """
        if self.is_empty():
            return None
        return self._items[0]

    def rear(self) -> Optional[T]:
        """
        View the rear element without removing it.

        Returns:
            The rear element if queue is not empty, None otherwise

        Time Complexity: O(1) - constant time
        """
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self) -> bool:
        """
        Check if the queue is empty.

        Returns:
            True if queue is empty, False otherwise

        Time Complexity: O(1) - constant time
        """
        return len(self._items) == 0

    def size(self) -> int:
        """
        Get the number of elements in the queue.

        Returns:
            The number of elements currently in the queue

        Time Complexity: O(1) - constant time
        """
        return len(self._items)

    def display(self) -> None:
        """
        Display the queue contents (front to rear).

        This is useful for debugging and visualization.
        """
        if self.is_empty():
            print("Queue is empty")
            return

        print("\nQueue (front to rear):")
        print("-" * 40)
        print("  Front -> ", end="")
        for i, item in enumerate(self._items):
            if i == len(self._items) - 1:
                print(f"{item}", end="")
            else:
                print(f"{item} -> ", end="")
        print(" <- Rear")
        print("-" * 40)
        print(f"Size: {self.size()}")

    def to_list(self) -> List[T]:
        """
        Convert queue to a list (front to rear order).

        Returns:
            List representation of the queue from front to rear
        """
        return list(self._items)


class CircularQueue(Generic[T]):
    """
    Circular Queue implementation using a fixed-size array.

    A circular queue (ring buffer) reuses space when elements are dequeued,
    making it memory-efficient for fixed-size queues. When the queue is full,
    adding a new element overwrites the oldest element.

    Useful for:
    - Fixed-size buffers
    - Sliding window problems
    - Memory-constrained environments
    """

    def __init__(self, capacity: int):
        """
        Initialize a circular queue with a fixed capacity.

        Args:
            capacity: Maximum number of elements the queue can hold
        """
        self._capacity = capacity
        self._items: List[Optional[T]] = [None] * capacity
        self._front = 0  # Index of front element
        self._rear = -1  # Index of rear element (-1 means empty)
        self._count = 0  # Number of elements currently in queue

    def enqueue(self, item: T) -> bool:
        """
        Add an element to the rear of the circular queue.

        Args:
            item: The element to add

        Returns:
            True if successfully added, False if queue is full
        """
        if self.is_full():
            return False

        # Move rear pointer (with wrap-around)
        self._rear = (self._rear + 1) % self._capacity
        self._items[self._rear] = item
        self._count += 1
        return True

    def dequeue(self) -> Optional[T]:
        """
        Remove and return the front element.

        Returns:
            The front element if queue is not empty, None otherwise
        """
        if self.is_empty():
            return None

        item = self._items[self._front]
        self._items[self._front] = None  # Clear the slot
        self._front = (self._front + 1) % self._capacity
        self._count -= 1
        return item

    def front(self) -> Optional[T]:
        """View the front element without removing it."""
        if self.is_empty():
            return None
        return self._items[self._front]

    def rear(self) -> Optional[T]:
        """View the rear element without removing it."""
        if self.is_empty():
            return None
        return self._items[self._rear]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return self._count == 0

    def is_full(self) -> bool:
        """Check if the queue is full."""
        return self._count == self._capacity

    def size(self) -> int:
        """Get the number of elements in the queue."""
        return self._count

    def capacity(self) -> int:
        """Get the maximum capacity of the queue."""
        return self._capacity


def demonstrate_queue():
    """
    Demonstrate Queue operations with various examples.
    """
    print("=" * 60)
    print("QUEUE DATA STRUCTURE DEMONSTRATION")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n### Example 1: Basic Queue Operations ###\n")
    print("Creating an empty queue...")
    queue = Queue[int]()
    print(f"Queue is empty: {queue.is_empty()}")
    print(f"Queue size: {queue.size()}")

    print("\nEnqueueing elements: 10, 20, 30, 40")
    for value in [10, 20, 30, 40]:
        queue.enqueue(value)
        print(f"  Enqueued {value}, front: {queue.front()}, rear: {queue.rear()}")

    queue.display()

    print("\nDequeueing elements:")
    while not queue.is_empty():
        front = queue.front()
        dequeued = queue.dequeue()
        print(f"  Front was: {front}, Dequeued: {dequeued}, Remaining size: {queue.size()}")

    print(f"\nQueue is empty: {queue.is_empty()}")

    # Example 2: Task scheduling simulation
    print("\n\n### Example 2: Task Scheduling Simulation ###\n")
    print("Simulating a printer queue:")
    
    printer_queue = Queue[str]()
    tasks = ["Document1.pdf", "Report.docx", "Image.png", "Spreadsheet.xlsx"]
    
    print("\nAdding print tasks:")
    for task in tasks:
        printer_queue.enqueue(task)
        print(f"  ✓ Added to queue: {task} (Queue size: {printer_queue.size()})")
    
    print("\nProcessing print queue (FIFO order):")
    while not printer_queue.is_empty():
        current_task = printer_queue.dequeue()
        print(f"  🖨️  Printing: {current_task}")
        print(f"     Remaining tasks: {printer_queue.size()}")

    # Example 3: Level-order traversal simulation
    print("\n\n### Example 3: Level-Order Traversal Simulation ###\n")
    print("Simulating BFS/level-order traversal of a tree:")
    print("""
        Tree structure:
              1
            /   \\
           2     3
          / \\   / \\
         4   5 6   7
    """)
    
    # Simulate level-order traversal
    bfs_queue = Queue[int]()
    bfs_queue.enqueue(1)  # Start with root
    
    print("\nLevel-order traversal:")
    level = 0
    while not bfs_queue.is_empty():
        level_size = bfs_queue.size()
        print(f"\nLevel {level}: ", end="")
        level_nodes = []
        
        # Process all nodes at current level
        for _ in range(level_size):
            node = bfs_queue.dequeue()
            level_nodes.append(str(node))
            
            # Add children (simulating tree structure)
            if node == 1:
                bfs_queue.enqueue(2)
                bfs_queue.enqueue(3)
            elif node == 2:
                bfs_queue.enqueue(4)
                bfs_queue.enqueue(5)
            elif node == 3:
                bfs_queue.enqueue(6)
                bfs_queue.enqueue(7)
        
        print(" -> ".join(level_nodes))
        level += 1

    # Example 4: Message queue simulation
    print("\n\n### Example 4: Message Queue Simulation ###\n")
    print("Simulating a message queue system:")
    
    message_queue = Queue[str]()
    
    # Producer adds messages
    messages = [
        "User login: alice",
        "Purchase: item_123",
        "User logout: bob",
        "Purchase: item_456",
        "User login: charlie"
    ]
    
    print("\nProducer adding messages:")
    for msg in messages:
        message_queue.enqueue(msg)
        print(f"  ✓ Enqueued: {msg}")
    
    print("\nConsumer processing messages (FIFO order):")
    while not message_queue.is_empty():
        msg = message_queue.dequeue()
        print(f"  📨 Processing: {msg}")

    # Example 5: Circular Queue
    print("\n\n### Example 5: Circular Queue (Fixed Size) ###\n")
    print("Creating a circular queue with capacity 3:")
    
    circ_queue = CircularQueue[int](capacity=3)
    
    print("\nEnqueueing elements:")
    for value in [10, 20, 30]:
        success = circ_queue.enqueue(value)
        print(f"  Enqueued {value}: Success={success}, Size={circ_queue.size()}")
    
    print(f"\nQueue is full: {circ_queue.is_full()}")
    print(f"Front: {circ_queue.front()}, Rear: {circ_queue.rear()}")
    
    print("\nTrying to enqueue when full:")
    success = circ_queue.enqueue(40)
    print(f"  Enqueued 40: Success={success} (queue is full)")
    
    print("\nDequeueing elements:")
    while not circ_queue.is_empty():
        item = circ_queue.dequeue()
        print(f"  Dequeued: {item}, Size: {circ_queue.size()}")
    
    print("\nEnqueueing after dequeue (space is reused):")
    for value in [50, 60]:
        circ_queue.enqueue(value)
        print(f"  Enqueued {value}, Front: {circ_queue.front()}, Rear: {circ_queue.rear()}")

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT QUEUES:")
    print("=" * 60)
    print("1. FIFO (First In First Out) principle")
    print("2. Main operations: enqueue(), dequeue(), front() - all O(1)")
    print("3. Time Complexity: O(1) for all basic operations")
    print("4. Space Complexity: O(n) where n is number of elements")
    print("5. Applications: BFS, task scheduling, message queues, buffers")
    print("6. Can be implemented using arrays, linked lists, or deque")
    print("7. Circular queues are memory-efficient for fixed-size buffers")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_queue()


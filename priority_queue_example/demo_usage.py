"""
Practical demonstration of using Priority Queue and Heap functions
"""

from priority_queue_implementation import MinHeap, MaxHeap, PriorityQueue


def main():
    print("=" * 70)
    print("INTERACTIVE PRIORITY QUEUE / HEAP FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Min-Heap Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Min-Heap object...")
    print("\n📝 Command:")
    print("    from priority_queue_implementation import MinHeap")
    print("    min_heap = MinHeap()")
    print("\n⚙️  Executing...")
    min_heap = MinHeap[int]()
    print("✓ Min-Heap created successfully!")
    print(f"  Heap is empty: {min_heap.is_empty()}")
    print(f"  Heap size: {min_heap.size()}")

    # ========================================================================
    # STEP 2: Insert Elements into Min-Heap
    # ========================================================================
    print("\n[STEP 2] Inserting elements into the min-heap:")
    print("\nMin-Heap property:")
    print("  - Parent is always <= Children")
    print("  - Root contains the minimum element")
    print("  - Elements are automatically arranged to maintain heap property")

    print("\n📝 Commands:")
    print("    min_heap.insert(30)")
    print("    min_heap.insert(10)")
    print("    min_heap.insert(50)")
    print("    min_heap.insert(20)")

    print("\n⚙️  Executing...")
    values = [30, 10, 50, 20]
    for value in values:
        min_heap.insert(value)
        print(f"  ✓ Inserted {value}, current min: {min_heap.peek()}")

    print("\n📝 Command:")
    print("    min_heap.display()")
    print("\n⚙️  Executing...")
    min_heap.display()

    # ========================================================================
    # STEP 3: Peek at Minimum Element
    # ========================================================================
    print("\n[STEP 3] Peeking at the minimum element:")
    print("-" * 70)
    print("Function signature: min_heap.peek()")
    print("Returns: Minimum element without removing it, or None if empty")
    print("-" * 70)

    print("\n📝 Command:")
    print("    min_element = min_heap.peek()")
    print("\n⚙️  Executing...")
    min_element = min_heap.peek()
    print(f"\n✓ Minimum element: {min_element}")
    print(f"  Heap size unchanged: {min_heap.size()}")
    print(f"  Heap array: {min_heap._heap}")

    # ========================================================================
    # STEP 4: Extract Minimum Element
    # ========================================================================
    print("\n[STEP 4] Extracting the minimum element:")
    print("-" * 70)
    print("Function signature: min_heap.extract_min()")
    print("Returns: Minimum element (removed from heap), or None if empty")
    print("-" * 70)

    print("\n📝 Command:")
    print("    extracted = min_heap.extract_min()")
    print("\n⚙️  Executing...")
    extracted = min_heap.extract_min()
    print(f"\n✓ Extracted element: {extracted}")
    print(f"  New minimum: {min_heap.peek()}")
    print(f"  New heap size: {min_heap.size()}")

    print("\n📝 Command:")
    print("    min_heap.display()")
    print("\n⚙️  Executing...")
    min_heap.display()

    # ========================================================================
    # STEP 5: Max-Heap Operations
    # ========================================================================
    print("\n[STEP 5] Working with Max-Heap:")
    print("-" * 70)
    print("Max-Heap: Parent >= Children (root is maximum)")
    print("-" * 70)

    print("\n📝 Command:")
    print("    max_heap = MaxHeap()")
    print("\n⚙️  Executing...")
    max_heap = MaxHeap[int]()
    
    print("\n📝 Commands:")
    print("    max_heap.insert(30)")
    print("    max_heap.insert(10)")
    print("    max_heap.insert(50)")
    print("    max_heap.insert(20)")
    print("\n⚙️  Executing...")
    for value in [30, 10, 50, 20]:
        max_heap.insert(value)
        print(f"  ✓ Inserted {value}, current max: {max_heap.peek()}")

    print(f"\n✓ Max-heap array: {max_heap._heap}")
    print(f"✓ Maximum element: {max_heap.peek()}")

    print("\n📝 Command:")
    print("    max_val = max_heap.extract_max()")
    print("\n⚙️  Executing...")
    max_val = max_heap.extract_max()
    print(f"✓ Extracted maximum: {max_val}")
    print(f"✓ New maximum: {max_heap.peek()}")

    # ========================================================================
    # STEP 6: Priority Queue
    # ========================================================================
    print("\n[STEP 6] Using Priority Queue:")
    print("-" * 70)
    print("Priority Queue uses min-heap internally")
    print("Lower priority number = Higher priority")
    print("-" * 70)

    print("\n📝 Command:")
    print("    pq = PriorityQueue()")
    print("\n⚙️  Executing...")
    pq = PriorityQueue[str]()
    print("✓ Priority Queue created")

    print("\n📝 Commands:")
    print("    pq.insert('Task A', priority=5)")
    print("    pq.insert('Task B', priority=1)  # Highest priority")
    print("    pq.insert('Task C', priority=3)")
    print("\n⚙️  Executing...")
    tasks = [
        ("Task A", 5),
        ("Task B", 1),
        ("Task C", 3)
    ]
    for task, priority in tasks:
        pq.insert(task, priority)
        print(f"  ✓ Inserted {task} with priority {priority}")

    print("\n📝 Command:")
    print("    pq.display()")
    print("\n⚙️  Executing...")
    pq.display()

    # ========================================================================
    # STEP 7: Extract from Priority Queue
    # ========================================================================
    print("\n[STEP 7] Extracting from Priority Queue:")
    print("-" * 70)
    print("Elements are extracted in priority order (lowest priority number first)")
    print("-" * 70)

    print("\n📝 Command:")
    print("    task = pq.extract_min()")
    print("\n⚙️  Executing...")
    
    print("\nExtracting tasks (highest priority first):")
    while not pq.is_empty():
        task = pq.extract_min()
        priority = pq.peek_priority() if not pq.is_empty() else None
        print(f"  ✓ Extracted: {task}")
        if priority is not None:
            print(f"    Next priority: {priority}")

    # ========================================================================
    # STEP 8: Building Heap from Array
    # ========================================================================
    print("\n[STEP 8] Building Heap from Existing Array:")
    print("-" * 70)
    print("More efficient than inserting elements one by one")
    print("Time Complexity: O(n) vs O(n log n) for n inserts")
    print("-" * 70)

    array = [9, 4, 7, 1, -2, 6, 5]
    print(f"\nOriginal array: {array}")

    print("\n📝 Command:")
    print("    heap = MinHeap(array)")
    print("\n⚙️  Executing...")
    heap = MinHeap(array)
    print(f"✓ Heap built from array")
    print(f"  Heap array: {heap._heap}")
    print(f"  Minimum: {heap.peek()}")

    print("\n📝 Command:")
    print("    heap.display()")
    print("\n⚙️  Executing...")
    heap.display()

    # ========================================================================
    # STEP 9: Practical Example - Task Scheduler
    # ========================================================================
    print("\n[STEP 9] Practical Example: Task Scheduler")
    print("-" * 70)
    print("Simulating OS process scheduler with priority queue")
    print("-" * 70)

    print("\n📝 Process:")
    print("    1. Create priority queue")
    print("    2. Add processes with priorities")
    print("    3. Execute processes in priority order")
    print("\n⚙️  Executing...")

    scheduler = PriorityQueue[str]()
    processes = [
        ("System Process", 1),
        ("User Process A", 3),
        ("User Process B", 3),
        ("Background Task", 5)
    ]

    print("\nAdding processes:")
    for process, priority in processes:
        scheduler.insert(process, priority)
        print(f"  ✓ Added {process} (priority {priority})")

    print("\nExecuting processes:")
    while not scheduler.is_empty():
        process = scheduler.extract_min()
        print(f"  🖥️  Executing: {process}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE PRIORITY QUEUE / HEAP:")
    print("=" * 70)
    print("""
1. CREATE MIN-HEAP:
   min_heap = MinHeap()              # Empty heap
   min_heap = MinHeap([3, 1, 4])    # Build from array (O(n))

2. INSERT INTO MIN-HEAP:
   min_heap.insert(item)             # Add element (O(log n))

3. EXTRACT MINIMUM:
   min_item = min_heap.extract_min() # Remove and return min (O(log n))
                                     # Returns None if empty

4. PEEK AT MINIMUM:
   min_item = min_heap.peek()        # View min without removing (O(1))
                                     # Returns None if empty

5. CREATE MAX-HEAP:
   max_heap = MaxHeap()              # Empty heap
   max_heap = MaxHeap([3, 1, 4])    # Build from array

6. MAX-HEAP OPERATIONS:
   max_heap.insert(item)             # Add element
   max_item = max_heap.extract_max() # Remove and return max
   max_item = max_heap.peek()        # View max without removing

7. CREATE PRIORITY QUEUE:
   pq = PriorityQueue()              # Uses min-heap internally

8. PRIORITY QUEUE OPERATIONS:
   pq.insert(item, priority)         # Add with priority (lower = higher priority)
   item = pq.extract_min()           # Get highest priority item
   item = pq.peek()                  # View highest priority item
   priority = pq.peek_priority()     # Get priority of top item

9. CHECK STATE:
   is_empty = heap.is_empty()        # Check if empty
   size = heap.size()                # Get number of elements

10. DISPLAY:
    heap.display()                   # Visual tree representation
    pq.display()                     # List priority -> item pairs
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()


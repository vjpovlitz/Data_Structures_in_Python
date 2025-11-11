"""
Practical demonstration of using Queue functions
"""

from queue_implementation import Queue, CircularQueue


def main():
    print("=" * 70)
    print("INTERACTIVE QUEUE FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Queue Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Queue object...")
    print("\n📝 Command:")
    print("    from queue_implementation import Queue")
    print("    queue = Queue()")
    print("\n⚙️  Executing...")
    queue = Queue[int]()
    print("✓ Queue created successfully!")
    print(f"  Queue is empty: {queue.is_empty()}")
    print(f"  Queue size: {queue.size()}")

    # ========================================================================
    # STEP 2: Enqueue Elements
    # ========================================================================
    print("\n[STEP 2] Enqueueing elements onto the queue:")
    print("\nQueue follows FIFO (First In First Out) principle:")
    print("  - Elements are added to the REAR (end)")
    print("  - Elements are removed from the FRONT (beginning)")
    print("  - First element enqueued will be first element dequeued")

    print("\n📝 Commands:")
    print("    queue.enqueue(10)")
    print("    queue.enqueue(20)")
    print("    queue.enqueue(30)")
    print("    queue.enqueue(40)")

    print("\n⚙️  Executing...")
    values = [10, 20, 30, 40]
    for value in values:
        queue.enqueue(value)
        print(f"  ✓ Enqueued {value}, front: {queue.front()}, rear: {queue.rear()}")

    print("\n📝 Command:")
    print("    queue.display()")
    print("\n⚙️  Executing...")
    queue.display()

    # ========================================================================
    # STEP 3: View Front and Rear Elements
    # ========================================================================
    print("\n[STEP 3] Viewing front and rear elements:")
    print("-" * 70)
    print("Functions: queue.front(), queue.rear()")
    print("Returns: Front/rear element without removing, or None if empty")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    front_element = queue.front()")
    print("    rear_element = queue.rear()")
    print("\n⚙️  Executing...")
    front_element = queue.front()
    rear_element = queue.rear()
    print(f"\n✓ Front element: {front_element}")
    print(f"✓ Rear element: {rear_element}")
    print(f"  Queue size unchanged: {queue.size()}")
    print(f"  Queue still contains: {queue.to_list()}")

    # ========================================================================
    # STEP 4: Dequeue Elements
    # ========================================================================
    print("\n[STEP 4] Dequeueing elements from the queue:")
    print("-" * 70)
    print("Function signature: queue.dequeue()")
    print("Returns: Front element (removed from queue), or None if empty")
    print("-" * 70)

    print("\n📝 Command:")
    print("    dequeued = queue.dequeue()")
    print("\n⚙️  Executing...")
    dequeued = queue.dequeue()
    print(f"\n✓ Dequeued element: {dequeued}")
    print(f"  New front element: {queue.front()}")
    print(f"  New rear element: {queue.rear()}")
    print(f"  New queue size: {queue.size()}")

    print("\n📝 Command:")
    print("    queue.display()")
    print("\n⚙️  Executing...")
    queue.display()

    # ========================================================================
    # STEP 5: Check Queue State
    # ========================================================================
    print("\n[STEP 5] Checking queue state:")
    print("-" * 70)
    print("Functions: queue.is_empty(), queue.size()")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    is_empty = queue.is_empty()")
    print("    size = queue.size()")
    print("\n⚙️  Executing...")
    is_empty = queue.is_empty()
    size = queue.size()
    print(f"\n✓ Queue is empty: {is_empty}")
    print(f"✓ Queue size: {size}")

    # ========================================================================
    # STEP 6: Dequeue All Remaining Elements
    # ========================================================================
    print("\n[STEP 6] Dequeueing all remaining elements:")
    print("\n📝 Command:")
    print("    while not queue.is_empty():")
    print("        element = queue.dequeue()")
    print("        print(element)")
    print("\n⚙️  Executing...")
    
    print("\nDequeueing elements (FIFO order - first in, first out):")
    while not queue.is_empty():
        element = queue.dequeue()
        print(f"  ✓ Dequeued: {element}, Remaining size: {queue.size()}")

    print(f"\n✓ Queue is now empty: {queue.is_empty()}")
    print(f"✓ Queue size: {queue.size()}")

    # ========================================================================
    # STEP 7: Practical Example - Task Queue
    # ========================================================================
    print("\n[STEP 7] Practical Example: Task Scheduling Queue")
    print("-" * 70)
    print("Simulating a CPU task scheduler using queue")
    print("-" * 70)

    print("\n📝 Process:")
    print("    1. Create a task queue")
    print("    2. Add tasks to the queue")
    print("    3. Process tasks in FIFO order")
    print("\n⚙️  Executing...")

    task_queue = Queue[str]()
    tasks = ["Task A", "Task B", "Task C", "Task D"]
    
    print("\nAdding tasks to queue:")
    for task in tasks:
        task_queue.enqueue(task)
        print(f"  ✓ Enqueued: {task}")

    print("\nProcessing tasks (FIFO order):")
    task_num = 1
    while not task_queue.is_empty():
        current_task = task_queue.dequeue()
        print(f"  [{task_num}] Processing: {current_task}")
        print(f"      Remaining tasks: {task_queue.size()}")
        task_num += 1

    # ========================================================================
    # STEP 8: Practical Example - Message Queue
    # ========================================================================
    print("\n[STEP 8] Practical Example: Message Queue System")
    print("-" * 70)
    print("Simulating producer-consumer pattern with message queue")
    print("-" * 70)

    message_queue = Queue[str]()
    
    print("\n📝 Producer adding messages:")
    messages = [
        "Message 1: User login",
        "Message 2: Data update",
        "Message 3: User logout"
    ]
    
    for msg in messages:
        message_queue.enqueue(msg)
        print(f"  ✓ Producer enqueued: {msg}")

    print("\n📝 Consumer processing messages:")
    print("\n⚙️  Executing...")
    while not message_queue.is_empty():
        msg = message_queue.dequeue()
        print(f"  📨 Consumer processed: {msg}")

    # ========================================================================
    # STEP 9: Circular Queue Example
    # ========================================================================
    print("\n[STEP 9] Circular Queue Example (Fixed Size)")
    print("-" * 70)
    print("Demonstrating circular queue with fixed capacity")
    print("-" * 70)

    print("\n📝 Command:")
    print("    circ_queue = CircularQueue(capacity=3)")
    print("\n⚙️  Executing...")
    circ_queue = CircularQueue[int](capacity=3)
    print("✓ Circular queue created with capacity 3")

    print("\n📝 Commands:")
    print("    circ_queue.enqueue(10)")
    print("    circ_queue.enqueue(20)")
    print("    circ_queue.enqueue(30)")
    print("\n⚙️  Executing...")
    for value in [10, 20, 30]:
        success = circ_queue.enqueue(value)
        print(f"  ✓ Enqueued {value}: Success={success}, Size={circ_queue.size()}")

    print(f"\n✓ Queue is full: {circ_queue.is_full()}")
    print(f"✓ Front: {circ_queue.front()}, Rear: {circ_queue.rear()}")

    print("\n📝 Command:")
    print("    item = circ_queue.dequeue()")
    print("\n⚙️  Executing...")
    item = circ_queue.dequeue()
    print(f"✓ Dequeued: {item}, Size: {circ_queue.size()}")
    print(f"✓ Front: {circ_queue.front()}, Rear: {circ_queue.rear()}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE QUEUE:")
    print("=" * 70)
    print("""
1. CREATE QUEUE:
   queue = Queue()              # For any type
   queue = Queue[int]()         # For integers specifically
   queue = Queue[str]()         # For strings specifically

2. ENQUEUE ELEMENTS:
   queue.enqueue(item)          # Add element to rear

3. DEQUEUE ELEMENTS:
   item = queue.dequeue()        # Remove and return front element
                                 # Returns None if queue is empty

4. VIEW ELEMENTS:
   front = queue.front()         # View front without removing
   rear = queue.rear()           # View rear without removing
                                 # Both return None if empty

5. CHECK STATE:
   is_empty = queue.is_empty()   # Check if queue is empty
   size = queue.size()           # Get number of elements

6. DISPLAY:
   queue.display()               # Visual representation

7. CONVERT TO LIST:
   items = queue.to_list()       # Get list copy (front to rear)

8. CIRCULAR QUEUE:
   circ_queue = CircularQueue(capacity=5)  # Fixed-size queue
   circ_queue.enqueue(item)      # Returns False if full
   circ_queue.is_full()          # Check if queue is full
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()


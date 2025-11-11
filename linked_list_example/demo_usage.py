"""
Practical demonstration of using Linked List functions
"""

from linked_list_implementation import SinglyLinkedList, DoublyLinkedList


def main():
    print("=" * 70)
    print("INTERACTIVE LINKED LIST FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Singly Linked List Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Singly Linked List object...")
    print("\n📝 Command:")
    print("    from linked_list_implementation import SinglyLinkedList")
    print("    sll = SinglyLinkedList()")
    print("\n⚙️  Executing...")
    sll = SinglyLinkedList[int]()
    print("✓ Singly Linked List created successfully!")
    print(f"  List is empty: {sll.head is None}")
    print(f"  List size: {sll.size}")

    # ========================================================================
    # STEP 2: Insert at Beginning
    # ========================================================================
    print("\n[STEP 2] Inserting elements at the beginning:")
    print("\nSingly Linked List properties:")
    print("  - Each node points to the next node")
    print("  - Insert at beginning: O(1) - very fast")
    print("  - Insert at end: O(n) - need to traverse")

    print("\n📝 Commands:")
    print("    sll.insert_at_beginning(3)")
    print("    sll.insert_at_beginning(2)")
    print("    sll.insert_at_beginning(1)")
    print("\n⚙️  Executing...")
    values = [3, 2, 1]
    for value in values:
        sll.insert_at_beginning(value)
        print(f"  ✓ Inserted {value} at beginning")

    print("\n📝 Command:")
    print("    sll.display()")
    print("\n⚙️  Executing...")
    sll.display()

    # ========================================================================
    # STEP 3: Insert at End
    # ========================================================================
    print("\n[STEP 3] Inserting elements at the end:")
    print("-" * 70)
    print("Insert at end requires traversing to the last node")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    sll.insert_at_end(4)")
    print("    sll.insert_at_end(5)")
    print("\n⚙️  Executing...")
    for value in [4, 5]:
        sll.insert_at_end(value)
        print(f"  ✓ Inserted {value} at end")

    print("\n📝 Command:")
    print("    sll.display()")
    print("\n⚙️  Executing...")
    sll.display()

    # ========================================================================
    # STEP 4: Search Operation
    # ========================================================================
    print("\n[STEP 4] Searching for values:")
    print("-" * 70)
    print("Function signature: sll.search(value)")
    print("Returns: True if found, False otherwise")
    print("Time Complexity: O(n)")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    found = sll.search(2)")
    print("    found = sll.search(6)")
    print("\n⚙️  Executing...")
    search_values = [2, 6]
    for value in search_values:
        found = sll.search(value)
        status = "✓ Found" if found else "✗ Not found"
        print(f"  Search {value}: {status}")

    # ========================================================================
    # STEP 5: Delete Operation
    # ========================================================================
    print("\n[STEP 5] Deleting values:")
    print("-" * 70)
    print("Function signature: sll.delete(value)")
    print("Returns: True if deleted, False if not found")
    print("Time Complexity: O(n)")
    print("-" * 70)

    print("\nCurrent list:")
    sll.display()

    print("\n📝 Command:")
    print("    success = sll.delete(2)")
    print("\n⚙️  Executing...")
    success = sll.delete(2)
    print(f"✓ Delete 2: {'Success' if success else 'Failed'}")
    sll.display()

    print("\n📝 Command:")
    print("    success = sll.delete(10)")
    print("\n⚙️  Executing...")
    success = sll.delete(10)
    print(f"✓ Delete 10: {'Success' if success else 'Failed (not found)'}")

    # ========================================================================
    # STEP 6: Get Element at Index
    # ========================================================================
    print("\n[STEP 6] Getting element at specific index:")
    print("-" * 70)
    print("Function signature: sll.get_at_index(index)")
    print("Returns: Value at index, or None if out of range")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    value = sll.get_at_index(0)")
    print("    value = sll.get_at_index(2)")
    print("\n⚙️  Executing...")
    indices = [0, 2, 10]
    for idx in indices:
        value = sll.get_at_index(idx)
        if value is not None:
            print(f"  Index {idx}: {value}")
        else:
            print(f"  Index {idx}: Out of range")

    # ========================================================================
    # STEP 7: Reverse Linked List
    # ========================================================================
    print("\n[STEP 7] Reversing the linked list:")
    print("-" * 70)
    print("Function signature: sll.reverse()")
    print("Reverses the list in-place")
    print("-" * 70)

    print("\nOriginal list:")
    sll.display()

    print("\n📝 Command:")
    print("    sll.reverse()")
    print("\n⚙️  Executing...")
    sll.reverse()
    print("✓ List reversed")

    print("\nReversed list:")
    sll.display()

    # ========================================================================
    # STEP 8: Convert to List
    # ========================================================================
    print("\n[STEP 8] Converting to Python list:")
    print("-" * 70)
    print("Function signature: sll.to_list()")
    print("Returns: Python list containing all elements")
    print("-" * 70)

    print("\n📝 Command:")
    print("    python_list = sll.to_list()")
    print("\n⚙️  Executing...")
    python_list = sll.to_list()
    print(f"✓ Python list: {python_list}")

    # ========================================================================
    # STEP 9: Doubly Linked List
    # ========================================================================
    print("\n[STEP 9] Working with Doubly Linked List:")
    print("-" * 70)
    print("Doubly Linked List: Each node points to both next and previous")
    print("Allows traversal in both directions")
    print("-" * 70)

    print("\n📝 Command:")
    print("    dll = DoublyLinkedList()")
    print("\n⚙️  Executing...")
    dll = DoublyLinkedList[int]()
    print("✓ Doubly Linked List created")

    print("\n📝 Commands:")
    print("    dll.insert_at_beginning(3)")
    print("    dll.insert_at_beginning(2)")
    print("    dll.insert_at_beginning(1)")
    print("\n⚙️  Executing...")
    for value in [3, 2, 1]:
        dll.insert_at_beginning(value)
        print(f"  ✓ Inserted {value} at beginning")

    print("\n📝 Commands:")
    print("    dll.insert_at_end(4)")
    print("    dll.insert_at_end(5)")
    print("\n⚙️  Executing...")
    for value in [4, 5]:
        dll.insert_at_end(value)
        print(f"  ✓ Inserted {value} at end")

    print("\n📝 Command:")
    print("    dll.display_forward()")
    print("\n⚙️  Executing...")
    dll.display_forward()

    print("\n📝 Command:")
    print("    dll.display_backward()")
    print("\n⚙️  Executing...")
    dll.display_backward()

    # ========================================================================
    # STEP 10: Practical Example - Browser History
    # ========================================================================
    print("\n[STEP 10] Practical Example: Browser History")
    print("-" * 70)
    print("Simulating browser history with doubly linked list")
    print("-" * 70)

    print("\n📝 Process:")
    print("    1. Create doubly linked list for history")
    print("    2. Add pages as user visits them")
    print("    3. Navigate forward/backward")
    print("\n⚙️  Executing...")

    history = DoublyLinkedList[str]()
    pages = ["google.com", "github.com", "stackoverflow.com"]

    print("\nVisiting pages:")
    for page in pages:
        history.insert_at_end(page)
        print(f"  → Visited: {page}")

    print("\nCurrent history:")
    history.display_forward()

    print("\nGoing back:")
    if history.tail:
        print(f"  ← Back to: {history.tail.data}")
        if history.tail.prev:
            print(f"  ← Back to: {history.tail.prev.data}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE LINKED LIST:")
    print("=" * 70)
    print("""
1. CREATE SINGLY LINKED LIST:
   sll = SinglyLinkedList()         # For any type
   sll = SinglyLinkedList[int]()    # For integers

2. INSERT OPERATIONS:
   sll.insert_at_beginning(value)   # O(1) - add at start
   sll.insert_at_end(value)         # O(n) - add at end
   sll.insert_after(target, value)  # O(n) - insert after target

3. DELETE OPERATION:
   success = sll.delete(value)      # O(n) - delete first occurrence
                                    # Returns True if deleted

4. SEARCH OPERATION:
   found = sll.search(value)        # O(n) - search for value
                                    # Returns True if found

5. ACCESS OPERATIONS:
   value = sll.get_at_index(index)  # O(n) - get value at index
   python_list = sll.to_list()      # O(n) - convert to list

6. REVERSE:
   sll.reverse()                     # O(n) - reverse in-place

7. DISPLAY:
   sll.display()                     # Show list structure

8. DOUBLY LINKED LIST:
   dll = DoublyLinkedList()          # Create doubly linked list
   dll.insert_at_beginning(value)    # O(1) - insert at start
   dll.insert_at_end(value)          # O(1) - insert at end
   dll.delete(value)                 # O(n) - delete value
   dll.display_forward()             # Show forward traversal
   dll.display_backward()            # Show backward traversal
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()


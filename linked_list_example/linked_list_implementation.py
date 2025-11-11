"""
Linked List Data Structure Implementation
=========================================

A Linked List is a linear data structure where elements are stored in nodes,
and each node points to the next node in the sequence. Unlike arrays, linked
lists don't store elements in contiguous memory locations.

Types:
- Singly Linked List: Each node points to next node
- Doubly Linked List: Each node points to both next and previous
- Circular Linked List: Last node points back to first

Key Operations:
- insert(value): Add element
- delete(value): Remove element
- search(value): Find element
- display(): Show all elements

Common Applications:
- Dynamic memory allocation
- Implementation of stacks, queues, graphs
- Undo/redo functionality
- Browser history
- Polynomial representation
"""

from typing import Optional, Generic, TypeVar

T = TypeVar('T')


class ListNode:
    """
    Node class for singly linked list.

    Each node contains:
    - data: The value stored in the node
    - next: Reference to the next node
    """

    def __init__(self, data: T):
        """
        Initialize a list node.

        Args:
            data: The value to store in the node
        """
        self.data = data
        self.next: Optional['ListNode'] = None

    def __repr__(self) -> str:
        """String representation of the node."""
        return f"ListNode({self.data})"


class SinglyLinkedList(Generic[T]):
    """
    Singly Linked List implementation.

    Each node points only to the next node.
    """

    def __init__(self):
        """Initialize an empty linked list."""
        self.head: Optional[ListNode] = None
        self.size: int = 0

    def insert_at_beginning(self, data: T) -> None:
        """
        Insert an element at the beginning of the list.

        Args:
            data: The value to insert

        Time Complexity: O(1)
        """
        new_node = ListNode(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at_end(self, data: T) -> None:
        """
        Insert an element at the end of the list.

        Args:
            data: The value to insert

        Time Complexity: O(n) where n is list length
        """
        new_node = ListNode(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        self.size += 1

    def insert_after(self, target_data: T, new_data: T) -> bool:
        """
        Insert an element after a specific value.

        Args:
            target_data: Value to insert after
            new_data: Value to insert

        Returns:
            True if insertion successful, False if target not found

        Time Complexity: O(n)
        """
        current = self.head
        while current:
            if current.data == target_data:
                new_node = ListNode(new_data)
                new_node.next = current.next
                current.next = new_node
                self.size += 1
                return True
            current = current.next
        return False

    def delete(self, data: T) -> bool:
        """
        Delete the first occurrence of a value.

        Args:
            data: The value to delete

        Returns:
            True if deletion successful, False if value not found

        Time Complexity: O(n)
        """
        if self.head is None:
            return False

        # If head node is to be deleted
        if self.head.data == data:
            self.head = self.head.next
            self.size -= 1
            return True

        # Search for node to delete
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next

        return False

    def search(self, data: T) -> bool:
        """
        Search for a value in the list.

        Args:
            data: The value to search for

        Returns:
            True if value exists, False otherwise

        Time Complexity: O(n)
        """
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def get_at_index(self, index: int) -> Optional[T]:
        """
        Get value at a specific index.

        Args:
            index: The index (0-based)

        Returns:
            Value at index, or None if index out of range

        Time Complexity: O(n)
        """
        if index < 0 or index >= self.size:
            return None

        current = self.head
        for _ in range(index):
            current = current.next
        return current.data

    def reverse(self) -> None:
        """
        Reverse the linked list in-place.

        Time Complexity: O(n)
        """
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def to_list(self) -> list:
        """
        Convert linked list to Python list.

        Returns:
            List containing all elements in order

        Time Complexity: O(n)
        """
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def display(self) -> None:
        """Display the linked list."""
        if self.head is None:
            print("Linked List is empty")
            return

        print("\nLinked List:")
        print("-" * 40)
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")
        print("-" * 40)
        print(f"Size: {self.size}")


class DoublyListNode:
    """
    Node class for doubly linked list.

    Each node contains:
    - data: The value stored in the node
    - next: Reference to the next node
    - prev: Reference to the previous node
    """

    def __init__(self, data: T):
        """
        Initialize a doubly linked list node.

        Args:
            data: The value to store in the node
        """
        self.data = data
        self.next: Optional['DoublyListNode'] = None
        self.prev: Optional['DoublyListNode'] = None

    def __repr__(self) -> str:
        """String representation of the node."""
        return f"DoublyListNode({self.data})"


class DoublyLinkedList(Generic[T]):
    """
    Doubly Linked List implementation.

    Each node points to both next and previous nodes.
    Allows traversal in both directions.
    """

    def __init__(self):
        """Initialize an empty doubly linked list."""
        self.head: Optional[DoublyListNode] = None
        self.tail: Optional[DoublyListNode] = None
        self.size: int = 0

    def insert_at_beginning(self, data: T) -> None:
        """
        Insert an element at the beginning of the list.

        Time Complexity: O(1)
        """
        new_node = DoublyListNode(data)

        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

    def insert_at_end(self, data: T) -> None:
        """
        Insert an element at the end of the list.

        Time Complexity: O(1) - we maintain tail pointer
        """
        new_node = DoublyListNode(data)

        if self.tail is None:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def delete(self, data: T) -> bool:
        """
        Delete the first occurrence of a value.

        Time Complexity: O(n)
        """
        current = self.head

        while current:
            if current.data == data:
                # Update previous node's next pointer
                if current.prev:
                    current.prev.next = current.next
                else:
                    # Deleting head
                    self.head = current.next

                # Update next node's prev pointer
                if current.next:
                    current.next.prev = current.prev
                else:
                    # Deleting tail
                    self.tail = current.prev

                self.size -= 1
                return True

            current = current.next

        return False

    def display_forward(self) -> None:
        """Display the list from head to tail."""
        if self.head is None:
            print("Doubly Linked List is empty")
            return

        print("\nDoubly Linked List (Forward):")
        print("-" * 40)
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" <-> ".join(elements))
        print("-" * 40)
        print(f"Size: {self.size}")

    def display_backward(self) -> None:
        """Display the list from tail to head."""
        if self.tail is None:
            print("Doubly Linked List is empty")
            return

        print("\nDoubly Linked List (Backward):")
        print("-" * 40)
        current = self.tail
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.prev
        print(" <-> ".join(elements))
        print("-" * 40)
        print(f"Size: {self.size}")


def demonstrate_linked_list():
    """
    Demonstrate Linked List operations with various examples.
    """
    print("=" * 60)
    print("LINKED LIST DEMONSTRATION")
    print("=" * 60)

    # Example 1: Singly Linked List basic operations
    print("\n### Example 1: Singly Linked List Operations ###\n")
    print("Creating a singly linked list...")

    sll = SinglyLinkedList[int]()
    print(f"List is empty: {sll.head is None}")

    print("\nInserting at beginning: 3, 2, 1")
    for value in [3, 2, 1]:
        sll.insert_at_beginning(value)
        print(f"  Inserted {value}")

    sll.display()

    print("\nInserting at end: 4, 5")
    for value in [4, 5]:
        sll.insert_at_end(value)
        print(f"  Inserted {value}")

    sll.display()

    print("\nSearching for values:")
    search_values = [2, 6, 5]
    for value in search_values:
        found = sll.search(value)
        status = "✓ Found" if found else "✗ Not found"
        print(f"  Search {value}: {status}")

    print("\nDeleting values:")
    delete_values = [2, 1, 10]
    for value in delete_values:
        success = sll.delete(value)
        status = "✓ Deleted" if success else "✗ Not found"
        print(f"  Delete {value}: {status}")
        if success:
            sll.display()

    # Example 2: Reversing linked list
    print("\n\n### Example 2: Reversing Linked List ###\n")
    print("Original list:")
    sll2 = SinglyLinkedList[int]()
    for value in [1, 2, 3, 4, 5]:
        sll2.insert_at_end(value)
    sll2.display()

    print("\nReversing the list...")
    sll2.reverse()
    sll2.display()

    # Example 3: Doubly Linked List
    print("\n\n### Example 3: Doubly Linked List Operations ###\n")
    print("Creating a doubly linked list...")

    dll = DoublyLinkedList[int]()
    print("\nInserting at beginning: 3, 2, 1")
    for value in [3, 2, 1]:
        dll.insert_at_beginning(value)

    print("\nInserting at end: 4, 5")
    for value in [4, 5]:
        dll.insert_at_end(value)

    dll.display_forward()
    dll.display_backward()

    print("\nDeleting value 3:")
    dll.delete(3)
    dll.display_forward()

    # Example 4: Practical use - Browser history simulation
    print("\n\n### Example 4: Browser History Simulation ###\n")
    print("Simulating browser history with doubly linked list:")

    history = DoublyLinkedList[str]()
    pages = ["google.com", "github.com", "stackoverflow.com", "reddit.com"]

    print("\nVisiting pages:")
    for page in pages:
        history.insert_at_end(page)
        print(f"  → Visited: {page}")

    print("\nCurrent history (forward):")
    history.display_forward()

    print("\nGoing back (backward traversal):")
    current = history.tail
    count = 0
    while current and count < 3:
        print(f"  ← Back to: {current.data}")
        current = current.prev
        count += 1

    # Example 5: Polynomial representation
    print("\n\n### Example 5: Polynomial Representation ###\n")
    print("Representing polynomial: 3x^2 + 2x + 1")
    print("Using linked list where each node stores (coefficient, exponent)")

    polynomial = SinglyLinkedList[tuple]()
    terms = [(3, 2), (2, 1), (1, 0)]  # (coefficient, exponent)

    for term in terms:
        polynomial.insert_at_end(term)

    polynomial.display()
    print("\nPolynomial terms:")
    current = polynomial.head
    terms_list = []
    while current:
        coeff, exp = current.data
        if exp == 0:
            terms_list.append(str(coeff))
        elif exp == 1:
            terms_list.append(f"{coeff}x")
        else:
            terms_list.append(f"{coeff}x^{exp}")
        current = current.next
    print(" + ".join(terms_list))

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT LINKED LISTS:")
    print("=" * 60)
    print("1. Dynamic size - can grow/shrink at runtime")
    print("2. No contiguous memory requirement")
    print("3. Singly Linked: O(1) insert at beginning, O(n) insert at end")
    print("4. Doubly Linked: O(1) insert at both ends")
    print("5. Search/Delete: O(n) for both types")
    print("6. Applications: stacks, queues, graphs, dynamic memory")
    print("7. Trade-off: Extra memory for pointers, but flexible size")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_linked_list()


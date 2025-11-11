"""
Stack Data Structure Implementation
===================================

A Stack is a linear data structure that follows the LIFO (Last In First Out)
principle. Elements are added and removed from the same end, called the "top".

Key Operations:
- push(item): Add an element to the top
- pop(): Remove and return the top element
- peek(): View the top element without removing it
- is_empty(): Check if stack is empty
- size(): Get the number of elements

Common Applications:
- Function call stack (recursion)
- Expression evaluation (infix to postfix)
- Undo/Redo operations
- Backtracking algorithms (DFS)
- Browser history
"""

from typing import Generic, TypeVar, Optional, List

T = TypeVar('T')


class Stack(Generic[T]):
    """
    Stack implementation using a Python list as the underlying storage.

    This is a dynamic stack that can grow as needed. The list's end
    represents the top of the stack for efficient O(1) operations.
    """

    def __init__(self):
        """Initialize an empty stack."""
        # Using list where:
        # - append() adds to the end (top of stack)
        # - pop() removes from the end (top of stack)
        # This gives us O(1) push and pop operations
        self._items: List[T] = []

    def push(self, item: T) -> None:
        """
        Add an element to the top of the stack.

        Args:
            item: The element to add to the stack

        Time Complexity: O(1) - amortized constant time
        """
        self._items.append(item)

    def pop(self) -> Optional[T]:
        """
        Remove and return the top element from the stack.

        Returns:
            The top element if stack is not empty, None otherwise

        Time Complexity: O(1) - constant time

        Raises:
            IndexError: If stack is empty (when using strict mode)
        """
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self) -> Optional[T]:
        """
        View the top element without removing it.

        Returns:
            The top element if stack is not empty, None otherwise

        Time Complexity: O(1) - constant time
        """
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self) -> bool:
        """
        Check if the stack is empty.

        Returns:
            True if stack is empty, False otherwise

        Time Complexity: O(1) - constant time
        """
        return len(self._items) == 0

    def size(self) -> int:
        """
        Get the number of elements in the stack.

        Returns:
            The number of elements currently in the stack

        Time Complexity: O(1) - constant time
        """
        return len(self._items)

    def display(self) -> None:
        """
        Display the stack contents (top to bottom).

        This is useful for debugging and visualization.
        """
        if self.is_empty():
            print("Stack is empty")
            return

        print("\nStack (top to bottom):")
        print("-" * 40)
        # Display from top (end of list) to bottom (start of list)
        for i in range(len(self._items) - 1, -1, -1):
            print(f"  [{i}] {self._items[i]}")
        print("-" * 40)
        print(f"Size: {self.size()}")

    def to_list(self) -> List[T]:
        """
        Convert stack to a list (top to bottom order).

        Returns:
            List representation of the stack from top to bottom
        """
        return self._items.copy()


def demonstrate_stack():
    """
    Demonstrate Stack operations with various examples.
    """
    print("=" * 60)
    print("STACK DATA STRUCTURE DEMONSTRATION")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n### Example 1: Basic Stack Operations ###\n")
    print("Creating an empty stack...")
    stack = Stack[int]()
    print(f"Stack is empty: {stack.is_empty()}")
    print(f"Stack size: {stack.size()}")

    print("\nPushing elements: 10, 20, 30, 40")
    for value in [10, 20, 30, 40]:
        stack.push(value)
        print(f"  Pushed {value}, top is now: {stack.peek()}")

    stack.display()

    print("\nPopping elements:")
    while not stack.is_empty():
        top = stack.peek()
        popped = stack.pop()
        print(f"  Peeked: {top}, Popped: {popped}, Remaining size: {stack.size()}")

    print(f"\nStack is empty: {stack.is_empty()}")

    # Example 2: String reversal
    print("\n\n### Example 2: String Reversal Using Stack ###\n")
    print("Original string: 'Hello World'")
    original = "Hello World"
    
    char_stack = Stack[str]()
    for char in original:
        char_stack.push(char)

    reversed_string = ""
    while not char_stack.is_empty():
        reversed_string += char_stack.pop()

    print(f"Reversed string: '{reversed_string}'")

    # Example 3: Balanced parentheses
    print("\n\n### Example 3: Balanced Parentheses Checker ###\n")
    
    def is_balanced(expression: str) -> bool:
        """
        Check if parentheses in an expression are balanced.

        Args:
            expression: String containing parentheses

        Returns:
            True if parentheses are balanced, False otherwise
        """
        stack = Stack[str]()
        pairs = {')': '(', '}': '{', ']': '['}

        for char in expression:
            if char in pairs.values():  # Opening bracket
                stack.push(char)
            elif char in pairs.keys():  # Closing bracket
                if stack.is_empty() or stack.pop() != pairs[char]:
                    return False

        return stack.is_empty()

    test_cases = [
        "()",
        "()[]{}",
        "([{}])",
        "((()))",
        "([)]",
        "(((",
        ")))",
        ""
    ]

    print("Testing balanced parentheses:")
    for expr in test_cases:
        result = is_balanced(expr)
        status = "✓ Balanced" if result else "✗ Unbalanced"
        print(f"  '{expr}' -> {status}")

    # Example 4: Undo/Redo simulation
    print("\n\n### Example 4: Undo Operation Simulation ###\n")
    print("Simulating text editor with undo functionality:")
    
    document = Stack[str]()
    undo_stack = Stack[str]()
    
    actions = ["Type 'Hello'", "Type ' World'", "Type '!'"]
    current_text = ""
    
    for action in actions:
        text_to_add = action.split("'")[1]  # Extract text from action
        current_text += text_to_add
        document.push(current_text)
        print(f"  {action} -> Document: '{current_text}'")
    
    print(f"\nCurrent document: '{document.peek()}'")
    
    print("\nUndoing last action:")
    document.pop()  # Remove last state
    if not document.is_empty():
        current_text = document.peek()
        print(f"  Document after undo: '{current_text}'")
    
    print("\nUndoing another action:")
    document.pop()
    if not document.is_empty():
        current_text = document.peek()
        print(f"  Document after undo: '{current_text}'")

    # Example 5: Postfix expression evaluation
    print("\n\n### Example 5: Postfix Expression Evaluation ###\n")
    
    def evaluate_postfix(expression: str) -> Optional[float]:
        """
        Evaluate a postfix (Reverse Polish Notation) expression.

        Args:
            expression: Postfix expression with space-separated tokens

        Returns:
            Result of the expression evaluation, or None if invalid
        """
        stack = Stack[float]()
        operators = {'+', '-', '*', '/'}

        tokens = expression.split()
        for token in tokens:
            if token not in operators:
                # It's a number
                try:
                    stack.push(float(token))
                except ValueError:
                    return None
            else:
                # It's an operator
                if stack.size() < 2:
                    return None
                
                b = stack.pop()
                a = stack.pop()
                
                if token == '+':
                    result = a + b
                elif token == '-':
                    result = a - b
                elif token == '*':
                    result = a * b
                elif token == '/':
                    if b == 0:
                        return None
                    result = a / b
                else:
                    return None
                
                stack.push(result)

        if stack.size() != 1:
            return None
        
        return stack.pop()

    postfix_expressions = [
        "3 4 +",
        "5 2 * 3 +",
        "10 2 / 5 +",
        "2 3 4 + *",
        "15 7 1 1 + - / 3 * 2 1 1 + + -"
    ]

    print("Evaluating postfix expressions:")
    for expr in postfix_expressions:
        result = evaluate_postfix(expr)
        print(f"  '{expr}' = {result}")

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT STACKS:")
    print("=" * 60)
    print("1. LIFO (Last In First Out) principle")
    print("2. Main operations: push(), pop(), peek() - all O(1)")
    print("3. Time Complexity: O(1) for all basic operations")
    print("4. Space Complexity: O(n) where n is number of elements")
    print("5. Applications: recursion, expression evaluation, undo/redo")
    print("6. Can be implemented using arrays/lists or linked lists")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_stack()


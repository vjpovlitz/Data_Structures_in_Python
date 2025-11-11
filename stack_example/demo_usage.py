"""
Practical demonstration of using Stack functions
"""

from stack_implementation import Stack


def main():
    print("=" * 70)
    print("INTERACTIVE STACK FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Stack Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Stack object...")
    print("\n📝 Command:")
    print("    from stack_implementation import Stack")
    print("    stack = Stack()")
    print("\n⚙️  Executing...")
    stack = Stack[int]()
    print("✓ Stack created successfully!")
    print(f"  Stack is empty: {stack.is_empty()}")
    print(f"  Stack size: {stack.size()}")

    # ========================================================================
    # STEP 2: Push Elements onto Stack
    # ========================================================================
    print("\n[STEP 2] Pushing elements onto the stack:")
    print("\nStack follows LIFO (Last In First Out) principle:")
    print("  - Elements are added to the TOP")
    print("  - Elements are removed from the TOP")
    print("  - Last element pushed will be first element popped")

    print("\n📝 Commands:")
    print("    stack.push(10)")
    print("    stack.push(20)")
    print("    stack.push(30)")
    print("    stack.push(40)")

    print("\n⚙️  Executing...")
    values = [10, 20, 30, 40]
    for value in values:
        stack.push(value)
        print(f"  ✓ Pushed {value}, top is now: {stack.peek()}")

    print("\n📝 Command:")
    print("    stack.display()")
    print("\n⚙️  Executing...")
    stack.display()

    # ========================================================================
    # STEP 3: Peek at Top Element
    # ========================================================================
    print("\n[STEP 3] Peeking at the top element:")
    print("-" * 70)
    print("Function signature: stack.peek()")
    print("Returns: Top element without removing it, or None if empty")
    print("-" * 70)

    print("\n📝 Command:")
    print("    top_element = stack.peek()")
    print("\n⚙️  Executing...")
    top_element = stack.peek()
    print(f"\n✓ Top element: {top_element}")
    print(f"  Stack size unchanged: {stack.size()}")
    print(f"  Stack still contains: {stack.to_list()}")

    # ========================================================================
    # STEP 4: Pop Elements from Stack
    # ========================================================================
    print("\n[STEP 4] Popping elements from the stack:")
    print("-" * 70)
    print("Function signature: stack.pop()")
    print("Returns: Top element (removed from stack), or None if empty")
    print("-" * 70)

    print("\n📝 Command:")
    print("    popped = stack.pop()")
    print("\n⚙️  Executing...")
    popped = stack.pop()
    print(f"\n✓ Popped element: {popped}")
    print(f"  New top element: {stack.peek()}")
    print(f"  New stack size: {stack.size()}")

    print("\n📝 Command:")
    print("    stack.display()")
    print("\n⚙️  Executing...")
    stack.display()

    # ========================================================================
    # STEP 5: Check Stack State
    # ========================================================================
    print("\n[STEP 5] Checking stack state:")
    print("-" * 70)
    print("Functions: stack.is_empty(), stack.size()")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    is_empty = stack.is_empty()")
    print("    size = stack.size()")
    print("\n⚙️  Executing...")
    is_empty = stack.is_empty()
    size = stack.size()
    print(f"\n✓ Stack is empty: {is_empty}")
    print(f"✓ Stack size: {size}")

    # ========================================================================
    # STEP 6: Pop All Remaining Elements
    # ========================================================================
    print("\n[STEP 6] Popping all remaining elements:")
    print("\n📝 Command:")
    print("    while not stack.is_empty():")
    print("        element = stack.pop()")
    print("        print(element)")
    print("\n⚙️  Executing...")
    
    print("\nPopping elements (LIFO order - last in, first out):")
    while not stack.is_empty():
        element = stack.pop()
        print(f"  ✓ Popped: {element}, Remaining size: {stack.size()}")

    print(f"\n✓ Stack is now empty: {stack.is_empty()}")
    print(f"✓ Stack size: {stack.size()}")

    # ========================================================================
    # STEP 7: Practical Example - String Reversal
    # ========================================================================
    print("\n[STEP 7] Practical Example: Reversing a String")
    print("-" * 70)
    print("Using stack to reverse a string character by character")
    print("-" * 70)

    original_string = "Hello World"
    print(f"\nOriginal string: '{original_string}'")

    print("\n📝 Process:")
    print("    1. Create a stack")
    print("    2. Push each character onto the stack")
    print("    3. Pop all characters to build reversed string")
    print("\n⚙️  Executing...")

    char_stack = Stack[str]()
    for char in original_string:
        char_stack.push(char)
        print(f"  ✓ Pushed '{char}'")

    reversed_string = ""
    while not char_stack.is_empty():
        char = char_stack.pop()
        reversed_string += char
        print(f"  ✓ Popped '{char}', building reversed string...")

    print(f"\n✓ Reversed string: '{reversed_string}'")

    # ========================================================================
    # STEP 8: Practical Example - Balanced Parentheses
    # ========================================================================
    print("\n[STEP 8] Practical Example: Checking Balanced Parentheses")
    print("-" * 70)
    print("Using stack to verify if parentheses are balanced")
    print("-" * 70)

    def check_balanced(expression: str) -> bool:
        """Helper function to check balanced parentheses."""
        stack = Stack[str]()
        pairs = {')': '(', '}': '{', ']': '['}

        for char in expression:
            if char in pairs.values():  # Opening bracket
                stack.push(char)
            elif char in pairs.keys():  # Closing bracket
                if stack.is_empty() or stack.pop() != pairs[char]:
                    return False
        return stack.is_empty()

    test_expressions = [
        "()",
        "()[]{}",
        "([{}])",
        "([)]",
        "((("
    ]

    print("\n📝 Function:")
    print("    def check_balanced(expression):")
    print("        stack = Stack()")
    print("        # ... implementation ...")
    print("        return stack.is_empty()")

    print("\n⚙️  Testing expressions:")
    for expr in test_expressions:
        result = check_balanced(expr)
        status = "✓ Balanced" if result else "✗ Unbalanced"
        print(f"  '{expr}' -> {status}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE STACK:")
    print("=" * 70)
    print("""
1. CREATE STACK:
   stack = Stack()              # For any type
   stack = Stack[int]()         # For integers specifically
   stack = Stack[str]()         # For strings specifically

2. PUSH ELEMENTS:
   stack.push(item)             # Add element to top

3. POP ELEMENTS:
   item = stack.pop()           # Remove and return top element
                                # Returns None if stack is empty

4. PEEK AT TOP:
   top = stack.peek()           # View top without removing
                                # Returns None if stack is empty

5. CHECK STATE:
   is_empty = stack.is_empty()  # Check if stack is empty
   size = stack.size()          # Get number of elements

6. DISPLAY:
   stack.display()              # Visual representation

7. CONVERT TO LIST:
   items = stack.to_list()      # Get list copy (top to bottom)
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()


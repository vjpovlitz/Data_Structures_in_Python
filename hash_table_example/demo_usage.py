"""
Practical demonstration of using Hash Table functions
"""

from hash_table_implementation import HashTable, SimpleHashSet


def main():
    print("=" * 70)
    print("INTERACTIVE HASH TABLE FUNCTION DEMONSTRATION")
    print("=" * 70)

    # ========================================================================
    # STEP 1: Create a Hash Table Object
    # ========================================================================
    print("\n[STEP 1] Creating a new Hash Table object...")
    print("\n📝 Command:")
    print("    from hash_table_implementation import HashTable")
    print("    ht = HashTable()")
    print("\n⚙️  Executing...")
    ht = HashTable[str, int](capacity=8)
    print("✓ Hash Table created successfully!")
    print(f"  Initial capacity: {ht.capacity}")
    print(f"  Initial size: {ht.size}")

    # ========================================================================
    # STEP 2: Insert Key-Value Pairs
    # ========================================================================
    print("\n[STEP 2] Inserting key-value pairs:")
    print("\nHash Table properties:")
    print("  - Maps keys to values")
    print("  - Average O(1) insert, get, delete operations")
    print("  - Uses hash function to determine bucket")

    print("\n📝 Commands:")
    print("    ht.insert('apple', 5)")
    print("    ht.insert('banana', 3)")
    print("    ht.insert('cherry', 8)")
    print("\n⚙️  Executing...")
    pairs = [
        ("apple", 5),
        ("banana", 3),
        ("cherry", 8),
        ("date", 2)
    ]
    for key, value in pairs:
        ht.insert(key, value)
        print(f"  ✓ Inserted {key}: {value}")

    print("\n📝 Command:")
    print("    ht.display()")
    print("\n⚙️  Executing...")
    ht.display()

    # ========================================================================
    # STEP 3: Get Values
    # ========================================================================
    print("\n[STEP 3] Retrieving values by key:")
    print("-" * 70)
    print("Function signature: ht.get(key)")
    print("Returns: Value if key exists, None otherwise")
    print("Time Complexity: O(1) average case")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    value = ht.get('apple')")
    print("    value = ht.get('grape')")
    print("\n⚙️  Executing...")
    lookup_keys = ["apple", "grape", "banana"]
    for key in lookup_keys:
        value = ht.get(key)
        if value is not None:
            print(f"  ✓ {key}: {value}")
        else:
            print(f"  ✗ {key}: Not found")

    # ========================================================================
    # STEP 4: Check if Key Exists
    # ========================================================================
    print("\n[STEP 4] Checking if keys exist:")
    print("-" * 70)
    print("Function signature: ht.contains(key)")
    print("Returns: True if key exists, False otherwise")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    exists = ht.contains('cherry')")
    print("    exists = ht.contains('mango')")
    print("\n⚙️  Executing...")
    check_keys = ["cherry", "mango"]
    for key in check_keys:
        exists = ht.contains(key)
        status = "✓ Exists" if exists else "✗ Not found"
        print(f"  {key}: {status}")

    # ========================================================================
    # STEP 5: Update Values
    # ========================================================================
    print("\n[STEP 5] Updating existing values:")
    print("-" * 70)
    print("Inserting with existing key updates the value")
    print("-" * 70)

    print("\nCurrent value of 'apple':")
    print(f"  apple: {ht.get('apple')}")

    print("\n📝 Command:")
    print("    ht.insert('apple', 10)")
    print("\n⚙️  Executing...")
    ht.insert("apple", 10)
    print("✓ Updated 'apple'")

    print("\nNew value of 'apple':")
    print(f"  apple: {ht.get('apple')}")

    # ========================================================================
    # STEP 6: Delete Key-Value Pairs
    # ========================================================================
    print("\n[STEP 6] Deleting key-value pairs:")
    print("-" * 70)
    print("Function signature: ht.delete(key)")
    print("Returns: True if deleted, False if key not found")
    print("-" * 70)

    print("\nCurrent hash table:")
    ht.display()

    print("\n📝 Command:")
    print("    success = ht.delete('banana')")
    print("\n⚙️  Executing...")
    success = ht.delete("banana")
    print(f"✓ Delete 'banana': {'Success' if success else 'Failed'}")

    print("\nAfter deletion:")
    ht.display()

    print("\n📝 Command:")
    print("    success = ht.delete('mango')")
    print("\n⚙️  Executing...")
    success = ht.delete("mango")
    print(f"✓ Delete 'mango': {'Success' if success else 'Failed (not found)'}")

    # ========================================================================
    # STEP 7: Get All Keys, Values, Items
    # ========================================================================
    print("\n[STEP 7] Getting all keys, values, and items:")
    print("-" * 70)
    print("Functions: ht.keys(), ht.values(), ht.items()")
    print("-" * 70)

    print("\n📝 Commands:")
    print("    keys = ht.keys()")
    print("    values = ht.values()")
    print("    items = ht.items()")
    print("\n⚙️  Executing...")
    keys = ht.keys()
    values = ht.values()
    items = ht.items()

    print(f"\n✓ Keys: {keys}")
    print(f"✓ Values: {values}")
    print(f"✓ Items: {items}")

    # ========================================================================
    # STEP 8: Hash Set
    # ========================================================================
    print("\n[STEP 8] Working with Hash Set:")
    print("-" * 70)
    print("Hash Set stores unique elements using hash table internally")
    print("-" * 70)

    print("\n📝 Command:")
    print("    hash_set = SimpleHashSet()")
    print("\n⚙️  Executing...")
    hash_set = SimpleHashSet[int]()
    print("✓ Hash Set created")

    print("\n📝 Commands:")
    print("    hash_set.add(1)")
    print("    hash_set.add(2)")
    print("    hash_set.add(3)")
    print("    hash_set.add(2)  # Duplicate")
    print("\n⚙️  Executing...")
    values = [1, 2, 3, 2, 3, 4]
    for value in values:
        hash_set.add(value)
        print(f"  ✓ Added {value}, size: {hash_set.size()}")

    hash_set.display()

    print("\n📝 Commands:")
    print("    exists = hash_set.contains(2)")
    print("    exists = hash_set.contains(5)")
    print("\n⚙️  Executing...")
    check_values = [2, 5]
    for value in check_values:
        exists = hash_set.contains(value)
        status = "✓ Exists" if exists else "✗ Not found"
        print(f"  {value}: {status}")

    # ========================================================================
    # STEP 9: Practical Example - Word Frequency
    # ========================================================================
    print("\n[STEP 9] Practical Example: Word Frequency Counter")
    print("-" * 70)
    print("Using hash table to count word frequencies in text")
    print("-" * 70)

    print("\n📝 Process:")
    print("    1. Create hash table")
    print("    2. Split text into words")
    print("    3. Count frequency of each word")
    print("\n⚙️  Executing...")

    word_freq = HashTable[str, int]()
    text = "the quick brown fox jumps over the lazy dog the fox"

    words = text.split()
    print(f"\nText: '{text}'")
    print("\nCounting word frequencies:")
    for word in words:
        current_count = word_freq.get(word) or 0
        word_freq.insert(word, current_count + 1)
        print(f"  {word}: {word_freq.get(word)}")

    print("\nFinal word frequencies:")
    for word in sorted(word_freq.keys()):
        count = word_freq.get(word)
        print(f"  {word}: {count}")

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("SUMMARY - HOW TO USE HASH TABLE:")
    print("=" * 70)
    print("""
1. CREATE HASH TABLE:
   ht = HashTable()                    # Default capacity 16
   ht = HashTable(capacity=32)         # Custom capacity
   ht = HashTable[str, int]()          # Type hints

2. INSERT KEY-VALUE PAIRS:
   ht.insert(key, value)               # O(1) average
                                       # Updates if key exists

3. GET VALUES:
   value = ht.get(key)                 # O(1) average
                                       # Returns None if not found

4. CHECK EXISTENCE:
   exists = ht.contains(key)           # O(1) average
                                       # Returns True/False

5. DELETE:
   success = ht.delete(key)            # O(1) average
                                       # Returns True if deleted

6. GET ALL:
   keys = ht.keys()                    # Get all keys
   values = ht.values()                # Get all values
   items = ht.items()                  # Get all (key, value) pairs

7. DISPLAY:
   ht.display()                        # Show hash table structure

8. HASH SET:
   hash_set = SimpleHashSet()          # Create hash set
   hash_set.add(item)                  # Add element
   exists = hash_set.contains(item)    # Check membership
   success = hash_set.remove(item)     # Remove element
   size = hash_set.size()              # Get size
   items = hash_set.to_list()          # Convert to list
    """)
    print("=" * 70)


if __name__ == "__main__":
    main()


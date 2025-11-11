"""
Hash Table (Hash Map) Data Structure Implementation
====================================================

A Hash Table is a data structure that implements an associative array,
mapping keys to values. It uses a hash function to compute an index into
an array of buckets, from which the desired value can be found.

Key Operations:
- insert(key, value): Add key-value pair
- get(key): Retrieve value by key
- delete(key): Remove key-value pair
- contains(key): Check if key exists

Common Applications:
- Database indexing
- Caching (LRU cache)
- Symbol tables in compilers
- Associative arrays
- Sets implementation
"""

from typing import Generic, TypeVar, Optional, List, Tuple
import hashlib

K = TypeVar('K')
V = TypeVar('V')


class HashTable(Generic[K, V]):
    """
    Hash Table implementation using chaining for collision resolution.

    Uses a list of lists (buckets) where each bucket stores key-value pairs.
    When collisions occur (same hash), items are chained in the same bucket.
    """

    def __init__(self, capacity: int = 16, load_factor: float = 0.75):
        """
        Initialize a hash table.

        Args:
            capacity: Initial number of buckets
            load_factor: Threshold for resizing (default 0.75)
        """
        self.capacity = capacity
        self.load_factor = load_factor
        self.size = 0
        self.buckets: List[List[Tuple[K, V]]] = [[] for _ in range(capacity)]

    def _hash(self, key: K) -> int:
        """
        Compute hash value for a key.

        Args:
            key: The key to hash

        Returns:
            Hash value (bucket index)
        """
        # Convert key to string and hash it
        key_str = str(key)
        # Use Python's built-in hash function
        hash_value = hash(key_str)
        # Ensure positive index
        return abs(hash_value) % self.capacity

    def _resize(self) -> None:
        """Resize the hash table when load factor is exceeded."""
        old_buckets = self.buckets
        old_capacity = self.capacity

        # Double the capacity
        self.capacity *= 2
        self.size = 0
        self.buckets = [[] for _ in range(self.capacity)]

        # Rehash all existing items
        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)

    def insert(self, key: K, value: V) -> None:
        """
        Insert a key-value pair into the hash table.

        Args:
            key: The key
            value: The value to associate with the key

        Time Complexity: O(1) average case, O(n) worst case
        """
        # Check if resize is needed
        if self.size >= self.capacity * self.load_factor:
            self._resize()

        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]

        # Check if key already exists (update value)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        # Key doesn't exist, add new pair
        bucket.append((key, value))
        self.size += 1

    def get(self, key: K) -> Optional[V]:
        """
        Retrieve the value associated with a key.

        Args:
            key: The key to look up

        Returns:
            The value if key exists, None otherwise

        Time Complexity: O(1) average case, O(n) worst case
        """
        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]

        for k, v in bucket:
            if k == key:
                return v

        return None

    def delete(self, key: K) -> bool:
        """
        Delete a key-value pair from the hash table.

        Args:
            key: The key to delete

        Returns:
            True if deletion successful, False if key not found

        Time Complexity: O(1) average case, O(n) worst case
        """
        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return True

        return False

    def contains(self, key: K) -> bool:
        """
        Check if a key exists in the hash table.

        Args:
            key: The key to check

        Returns:
            True if key exists, False otherwise

        Time Complexity: O(1) average case, O(n) worst case
        """
        return self.get(key) is not None

    def keys(self) -> List[K]:
        """
        Get all keys in the hash table.

        Returns:
            List of all keys

        Time Complexity: O(n) where n is number of key-value pairs
        """
        result = []
        for bucket in self.buckets:
            for key, value in bucket:
                result.append(key)
        return result

    def values(self) -> List[V]:
        """
        Get all values in the hash table.

        Returns:
            List of all values

        Time Complexity: O(n) where n is number of key-value pairs
        """
        result = []
        for bucket in self.buckets:
            for key, value in bucket:
                result.append(value)
        return result

    def items(self) -> List[Tuple[K, V]]:
        """
        Get all key-value pairs in the hash table.

        Returns:
            List of (key, value) tuples

        Time Complexity: O(n) where n is number of key-value pairs
        """
        result = []
        for bucket in self.buckets:
            result.extend(bucket)
        return result

    def display(self) -> None:
        """Display the hash table structure."""
        print("\nHash Table:")
        print("-" * 40)
        print(f"Capacity: {self.capacity}")
        print(f"Size: {self.size}")
        print(f"Load Factor: {self.size / self.capacity:.2f}")
        print("-" * 40)

        for i, bucket in enumerate(self.buckets):
            if bucket:
                pairs = [f"{k}:{v}" for k, v in bucket]
                print(f"Bucket {i}: {' -> '.join(pairs)}")
        print("-" * 40)


class SimpleHashSet(Generic[K]):
    """
    Simple HashSet implementation using hash table.

    A set that stores unique elements using a hash table internally.
    """

    def __init__(self):
        """Initialize an empty hash set."""
        self.hash_table = HashTable[K, bool]()
        # Values are always True, we only care about keys

    def add(self, item: K) -> None:
        """
        Add an element to the set.

        Args:
            item: The element to add
        """
        self.hash_table.insert(item, True)

    def remove(self, item: K) -> bool:
        """
        Remove an element from the set.

        Args:
            item: The element to remove

        Returns:
            True if removal successful, False if item not found
        """
        return self.hash_table.delete(item)

    def contains(self, item: K) -> bool:
        """
        Check if an element is in the set.

        Args:
            item: The element to check

        Returns:
            True if element exists, False otherwise
        """
        return self.hash_table.contains(item)

    def size(self) -> int:
        """Get the number of elements in the set."""
        return self.hash_table.size

    def to_list(self) -> List[K]:
        """Convert set to a list."""
        return self.hash_table.keys()

    def display(self) -> None:
        """Display the set contents."""
        print(f"\nHash Set: {self.to_list()}")
        print(f"Size: {self.size()}")


def demonstrate_hash_table():
    """
    Demonstrate Hash Table operations with various examples.
    """
    print("=" * 60)
    print("HASH TABLE DEMONSTRATION")
    print("=" * 60)

    # Example 1: Basic hash table operations
    print("\n### Example 1: Basic Hash Table Operations ###\n")
    print("Creating a hash table...")

    ht = HashTable[str, int](capacity=8)
    print(f"Initial capacity: {ht.capacity}")

    print("\nInserting key-value pairs:")
    pairs = [
        ("apple", 5),
        ("banana", 3),
        ("cherry", 8),
        ("date", 2),
        ("elderberry", 6)
    ]

    for key, value in pairs:
        ht.insert(key, value)
        print(f"  Inserted {key}: {value}")

    ht.display()

    # Example 2: Retrieval operations
    print("\n\n### Example 2: Retrieval Operations ###\n")
    lookup_keys = ["apple", "banana", "grape", "cherry"]
    for key in lookup_keys:
        value = ht.get(key)
        if value is not None:
            print(f"  {key}: {value}")
        else:
            print(f"  {key}: Not found")

    # Example 3: Update and delete
    print("\n\n### Example 3: Update and Delete Operations ###\n")
    print("Updating 'apple' value from 5 to 10:")
    ht.insert("apple", 10)
    print(f"  apple: {ht.get('apple')}")

    print("\nDeleting 'banana':")
    success = ht.delete("banana")
    print(f"  Delete successful: {success}")
    print(f"  banana: {ht.get('banana')}")

    ht.display()

    # Example 4: Hash set operations
    print("\n\n### Example 4: Hash Set Operations ###\n")
    print("Creating a hash set...")

    hash_set = SimpleHashSet[int]()
    values = [1, 2, 3, 4, 5, 2, 3]  # Note: duplicates

    print("\nAdding values (duplicates ignored):")
    for value in values:
        hash_set.add(value)
        print(f"  Added {value}, size: {hash_set.size()}")

    hash_set.display()

    print("\nChecking membership:")
    check_values = [2, 6, 3]
    for value in check_values:
        exists = hash_set.contains(value)
        status = "✓ Exists" if exists else "✗ Not found"
        print(f"  {value}: {status}")

    # Example 5: Practical use - Word frequency counter
    print("\n\n### Example 5: Word Frequency Counter ###\n")
    print("Using hash table to count word frequencies:")

    word_freq = HashTable[str, int]()
    text = "the quick brown fox jumps over the lazy dog the fox"

    words = text.split()
    for word in words:
        current_count = word_freq.get(word) or 0
        word_freq.insert(word, current_count + 1)

    print("\nWord frequencies:")
    for word in word_freq.keys():
        count = word_freq.get(word)
        print(f"  {word}: {count}")

    # Example 6: Practical use - Cache simulation
    print("\n\n### Example 6: Simple Cache Simulation ###\n")
    print("Simulating a simple cache with hash table:")

    cache = HashTable[str, str](capacity=4)
    cache_items = [
        ("user:123", "John Doe"),
        ("user:456", "Jane Smith"),
        ("user:789", "Bob Johnson"),
        ("user:101", "Alice Brown")
    ]

    print("\nCaching items:")
    for key, value in cache_items:
        cache.insert(key, value)
        print(f"  Cached {key}: {value}")

    print("\nRetrieving from cache:")
    cache_keys = ["user:123", "user:999", "user:456"]
    for key in cache_keys:
        value = cache.get(key)
        if value:
            print(f"  Cache hit: {key} -> {value}")
        else:
            print(f"  Cache miss: {key}")

    print("\n" + "=" * 60)
    print("KEY POINTS ABOUT HASH TABLES:")
    print("=" * 60)
    print("1. Average time complexity: O(1) for insert, get, delete")
    print("2. Worst case: O(n) when all keys hash to same bucket")
    print("3. Uses hash function to map keys to bucket indices")
    print("4. Collision resolution: chaining (or open addressing)")
    print("5. Load factor determines when to resize")
    print("6. Applications: databases, caches, symbol tables, sets")
    print("7. Trade-off: Fast access but requires good hash function")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_hash_table()


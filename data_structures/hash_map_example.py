"""
hash_map_example.py

Implements a simple hash map (dictionary) using separate chaining to handle collisions.
This is a basic version of how hash tables work under the hood.

Includes:
- put(key, value)
- get(key)
- remove(key)
"""

class HashMap:
    def __init__(self, size=10):
        """
        Initializes the hash map with a fixed-size array of buckets.

        Args:
            size (int): Number of buckets in the hash table.
        """
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _hash(self, key):
        """
        Computes the hash index for a given key.

        Args:
            key: The key to hash.

        Returns:
            int: Index in the buckets array.
        """
        return hash(key) % self.size

    def put(self, key, value):
        """
        Inserts or updates the value for the given key.

        Args:
            key: Key to insert.
            value: Value to associate with the key.
        """
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        """
        Retrieves the value for the given key, or None if not found.

        Args:
            key: Key to look up.

        Returns:
            The value associated with the key or None.
        """
        index = self._hash(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def remove(self, key):
        """
        Removes the key-value pair from the map, if it exists.

        Args:
            key: The key to remove.
        """
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return


if __name__ == "__main__":
    # Demo
    map = HashMap()

    map.put("apple", 10)
    map.put("banana", 20)
    map.put("orange", 30)

    print("apple:", map.get("apple"))
    print("banana:", map.get("banana"))
    print("grape:", map.get("grape"))

    map.put("banana", 99)  # Update
    print("banana (updated):", map.get("banana"))

    map.remove("apple")
    print("apple (after removal):", map.get("apple"))

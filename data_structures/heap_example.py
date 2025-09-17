"""
heap_example.py

Demonstrates how to use Python's built-in `heapq` module to manage a min-heap.
Heaps are useful for efficiently retrieving the smallest (or largest) element.

Operations shown:
- heapify (convert list to heap)
- heappush (insert into heap)
- heappop (remove smallest)
- heapreplace (pop & push in one step)
"""

import heapq

def main():
    # Initial unordered list
    nums = [20, 5, 15, 1, 30, 10]
    print("Original list:", nums)

    # Convert list to a heap (in-place)
    heapq.heapify(nums)
    print("Heapified:", nums)

    # Push new elements
    heapq.heappush(nums, 3)
    print("After heappush(3):", nums)

    # Pop the smallest element
    smallest = heapq.heappop(nums)
    print("heappop() ->", smallest)
    print("After pop:", nums)

    # Replace the smallest with a new value
    heapq.heapreplace(nums, 8)
    print("After heapreplace(8):", nums)

    # Get n smallest and n largest elements from any iterable
    print("3 smallest:", heapq.nsmallest(3, nums))
    print("3 largest:", heapq.nlargest(3, nums))


if __name__ == "__main__":
    main()

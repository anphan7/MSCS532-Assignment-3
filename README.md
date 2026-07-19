# MSCS532 Assignment 3

Requires Python 3 (no external dependencies).

## Part 1 — Randomized Quicksort

[randomized_quicksort.py](randomized_quicksort.py) sorts a comma-separated list
of integers read from stdin:

```bash
echo "5,3,8,3,1,9,2,3" | python3 randomized_quicksort.py
```

## Part 2 — Hash Table with Chaining

[hash_table.py](hash_table.py) provides a `HashTable` class with `insert`,
`search`, and `delete`:

```python
from hash_table import HashTable

ht = HashTable()
ht.insert("apple", 3)
print(ht.search("apple"))   # 3
ht.delete("apple")
print(ht.search("apple"))   # None
```

## Summary of Findings

Randomized Quicksort has an expected time complexity of O(n log n) because
random pivot selection limits the expected number of comparisons, preventing
sorted or reverse-sorted inputs from consistently producing worst-case
partitions. The experimental results support this analysis, although repeated
values reduce its advantage unless three-way partitioning is used.

For chained hash tables, operations remain O(1) expected when the load factor
is bounded through effective hashing and dynamic resizing.

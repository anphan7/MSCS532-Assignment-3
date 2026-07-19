import random
import sys


class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]
        self.prime = (1 << 61) - 1
        self.a = random.randint(1, self.prime - 1)
        self.b = random.randint(0, self.prime - 1)

    def _hash(self, key):
        k = hash(key) % self.prime
        return ((self.a * k + self.b) % self.prime) % self.capacity

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, (existingKey, _) in enumerate(bucket):
            if existingKey == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1
        if self.size > self.capacity * 0.75:
            self._resize(self.capacity * 2)

    def search(self, key):
        index = self._hash(key)
        for existingKey, value in self.buckets[index]:
            if existingKey == key:
                return value
        return None

    def delete(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, (existingKey, _) in enumerate(bucket):
            if existingKey == key:
                bucket.pop(i)
                self.size -= 1
                if self.capacity > 8 and self.size < self.capacity * 0.25:
                    self._resize(self.capacity // 2)
                return True
        return False

    def _resize(self, newCapacity):
        oldBuckets = self.buckets
        self.capacity = newCapacity
        self.buckets = [[] for _ in range(newCapacity)]
        self.size = 0
        for bucket in oldBuckets:
            for key, value in bucket:
                self.insert(key, value)

    def __len__(self):
        return self.size

    def __contains__(self, key):
        return self.search(key) is not None

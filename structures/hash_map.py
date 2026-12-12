"""
Hash map (a dictionary), using separate chaining.

This is how Python's dict gets O(1) lookups (quiz question 1!).

How it works:
    - Keep a list of "buckets". Each bucket is a small list of (key, value) pairs.
    - To find a key's bucket:  index = hash(key) % capacity
    - Two different keys can land in the same bucket (a "collision"). That's
      why each bucket is a list: you scan just that one short list.
    - If buckets get too full, lookups slow down. So when
      size / capacity > 0.75 after an insert, double the capacity and
      re-insert every pair ("rehashing"). 0.75 is called the load factor.

Rules:
    - You may NOT use a dict or set anywhere in this file. Lists and tuples only.
    - Default capacity is 8.

Target complexity: put, get, remove, contains all O(1) on average.

Docs drill:
    1. In a Python shell, run  help(hash)  then try  hash("cat"), hash(42),
       hash((1, 2)), and  hash([1, 2]). Why does the last one fail?
       (Hint: what would happen to a list key if someone appended to it
       after you stored it in a bucket?)
    2. Look up the data model docs:  python -m pydoc -b  then search for
       __hash__ . Read the first paragraph about __hash__ and __eq__.
       The test file uses a class with a fixed __hash__ to force collisions.
"""


class HashMap:
    def __init__(self, capacity=8):
        raise NotImplementedError

    @property
    def capacity(self):
        """Number of buckets."""
        raise NotImplementedError

    def __len__(self):
        """Number of key-value pairs stored."""
        raise NotImplementedError

    def put(self, key, value):
        """Insert or update key. Resize if size / capacity > 0.75 afterwards."""
        raise NotImplementedError

    def get(self, key, default=None):
        """Return the value for key, or default if key is missing."""
        raise NotImplementedError

    def __getitem__(self, key):
        """Makes my_map[key] work. Raise KeyError if key is missing."""
        raise NotImplementedError

    def __contains__(self, key):
        """Makes 'key in my_map' work."""
        raise NotImplementedError

    def remove(self, key):
        """Delete key. Raise KeyError if key is missing."""
        raise NotImplementedError

    def keys(self):
        """Return a list of all keys, in any order."""
        raise NotImplementedError

from collections import OrderedDict


class LRUCache:
    """LRU cache using OrderedDict."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def access(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            self.cache[key] = True

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def items(self):
        return list(self.cache.keys())


if __name__ == "__main__":
    cache = LRUCache(capacity=3)

    for key in ["A", "B", "C", "A", "D"]:
        cache.access(key)

    print("Cache:", cache.items())

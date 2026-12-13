"""String-key hash map using separate linked-list chaining."""
class Pair:
    """One node in a hash bucket chain."""
    def __init__(self, key, value, next_pair=None):
        self.key = key; self.value = value; self.next = next_pair

class HashMap:
    """Separate chaining map with load-factor based rehashing."""
    def __init__(self):
        self.buckets = [None] * 8
        self.count = 0

    def _index(self, key):
        value = 0
        for byte in key.encode('utf-8'):
            value = (value * 31 + byte) & 0xffffffffffffffff
        return value % len(self.buckets)

    def _find(self, key):
        pair = self.buckets[self._index(key)]
        while pair:
            if pair.key == key: return pair
            pair = pair.next
        return None

    def get(self, key):
        pair = self._find(key)
        return pair.value if pair else None

    def contains(self, key): return self._find(key) is not None
    def size(self): return self.count

    def put(self, key, value):
        pair = self._find(key)
        if pair:
            pair.value = value; return
        index = self._index(key)
        self.buckets[index] = Pair(key, value, self.buckets[index]); self.count += 1
        if self.count / len(self.buckets) > .75:
            old = self.buckets
            self.buckets = [None] * (2 * len(old)); self.count = 0
            for bucket in old:
                while bucket:
                    self.put(bucket.key, bucket.value); bucket = bucket.next

    def remove(self, key):
        index = self._index(key); pair = self.buckets[index]; previous = None
        while pair:
            if pair.key == key:
                if previous: previous.next = pair.next
                else: self.buckets[index] = pair.next
                self.count -= 1; return pair.value
            previous = pair; pair = pair.next
        return None

    def keys(self):
        result = []
        for bucket in self.buckets:
            while bucket:
                result.append(bucket.key); bucket = bucket.next
        return result

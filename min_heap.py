"""Indexed min heap; each entry records its own heap index."""
class MinHeap:
    """Maintain minimum expiry with removable indexed entries."""
    def __init__(self): self.items = []
    def size(self): return len(self.items)
    def peek(self): return self.items[0] if self.items else None
    def _key(self, entry): return (entry.expire_at, entry.key)
    def _swap(self, a, b):
        self.items[a], self.items[b] = self.items[b], self.items[a]
        self.items[a].heap_index = a; self.items[b].heap_index = b
    def _heapify_up(self, index):
        while index:
            parent = (index - 1) // 2
            if self._key(self.items[parent]) <= self._key(self.items[index]): break
            self._swap(parent, index); index = parent
        return index
    def _heapify_down(self, index):
        while 2 * index + 1 < len(self.items):
            child = 2 * index + 1
            if child + 1 < len(self.items) and self._key(self.items[child + 1]) < self._key(self.items[child]): child += 1
            if self._key(self.items[index]) <= self._key(self.items[child]): break
            self._swap(index, child); index = child
    def push(self, entry):
        entry.heap_index = len(self.items); self.items.append(entry); self._heapify_up(entry.heap_index)
    def remove(self, entry):
        index = entry.heap_index
        if index is None: return
        last = self.items.pop(); entry.heap_index = None
        if index < len(self.items):
            self.items[index] = last; last.heap_index = index
            self._heapify_down(self._heapify_up(index))
    def pop(self):
        entry = self.peek()
        if entry: self.remove(entry)
        return entry

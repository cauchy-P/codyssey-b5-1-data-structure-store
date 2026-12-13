"""Doubly linked list with constant-time node moves and removals."""
class Node:
    """One doubly linked node."""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class LinkedList:
    """Maintain endpoints and allow O(1) operations on known nodes."""
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_front(self, data):
        node = Node(data); self._attach_front(node); return node

    def _attach_front(self, node):
        node.prev = None; node.next = self.head
        if self.head: self.head.prev = node
        else: self.tail = node
        self.head = node

    def insert_back(self, data):
        node = Node(data); node.prev = self.tail
        if self.tail: self.tail.next = node
        else: self.head = node
        self.tail = node
        return node

    def remove_node(self, node):
        if node.prev: node.prev.next = node.next
        else: self.head = node.next
        if node.next: node.next.prev = node.prev
        else: self.tail = node.prev
        node.prev = node.next = None
        return node.data

    def remove_front(self):
        return self.remove_node(self.head) if self.head else None

    def remove_back(self):
        return self.remove_node(self.tail) if self.tail else None

    def move_to_front(self, node):
        if node is not self.head:
            self.remove_node(node); self._attach_front(node)

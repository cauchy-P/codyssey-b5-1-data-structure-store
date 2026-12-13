"""Mini Redis CLI backed by an explicit hash map, linked list and min heap."""
import shlex
import time
from hash_map import HashMap
from linked_list import LinkedList
from min_heap import MinHeap

class Entry:
    def __init__(self, key, value):
        self.key = key; self.value = value
        self.expire_at = None; self.heap_index = None; self.lru_node = None

class MiniRedis:
    """Track bytes, most recent use, and expiration for each string entry."""
    def __init__(self, clock=time.monotonic):
        self.data = HashMap(); self.lru = LinkedList(); self.expirations = MinHeap()
        self.maxmemory = 0; self.used_memory = 0; self.evicted_keys = 0; self.clock = clock

    def _bytes(self, key, value): return len(key.encode('utf-8')) + len(value.encode('utf-8'))
    def _delete(self, entry):
        self.data.remove(entry.key); self.lru.remove_node(entry.lru_node)
        self.expirations.remove(entry); self.used_memory -= self._bytes(entry.key, entry.value)
    def _expire(self):
        while self.expirations.peek() and self.expirations.peek().expire_at <= self.clock():
            self._delete(self.expirations.peek())
    def _evict(self):
        while self.maxmemory and self.used_memory > self.maxmemory:
            self._delete(self.lru.tail.data); self.evicted_keys += 1

    def execute(self, line):
        try: parts = shlex.split(line)
        except ValueError: return '(error) ERR invalid quoting'
        if not parts: return ''
        command = parts[0].upper(); args = parts[1:]
        self._expire()
        counts = [('SET',2), ('GET',1), ('DEL',1), ('EXISTS',1), ('DBSIZE',0), ('KEYS',0), ('INFO',1), ('CONFIG',3), ('EXPIRE',2), ('TTL',1)]
        known = False
        for name, count in counts:
            if command == name:
                known = True
                if len(args) != count: return f"(error) ERR wrong number of arguments for '{command}' command"
                break
        if not known: return f"(error) ERR unknown command '{parts[0]}'"
        if command == 'SET':
            key, value = args
            if self.maxmemory and self._bytes(key, value) > self.maxmemory:
                return "(error) OOM command not allowed when used_memory > 'maxmemory'"
            old = self.data.get(key)
            if old: self._delete(old)
            entry = Entry(key, value); entry.lru_node = self.lru.insert_front(entry)
            self.data.put(key, entry); self.used_memory += self._bytes(key, value); self._evict()
            return 'OK'
        if command == 'GET':
            entry = self.data.get(args[0])
            if not entry: return '(nil)'
            self.lru.move_to_front(entry.lru_node); return '"' + entry.value + '"'
        if command in ('DEL', 'EXISTS'):
            entry = self.data.get(args[0])
            if entry and command == 'DEL': self._delete(entry)
            return '(integer) ' + ('1' if entry else '0')
        if command == 'DBSIZE': return f'(integer) {self.data.size()}'
        if command == 'KEYS':
            keys = self.data.keys()
            return '\n'.join(f'{i}. "{key}"' for i, key in enumerate(keys, 1)) if keys else '(empty array)'
        if command == 'INFO':
            if args[0].lower() != 'memory': return '(error) ERR unsupported INFO section'
            return f'used_memory:{self.used_memory}\nmaxmemory:{self.maxmemory}\nevicted_keys:{self.evicted_keys}'
        if command == 'CONFIG':
            if args[0].upper() != 'SET' or args[1].lower() != 'maxmemory': return '(error) ERR unsupported CONFIG'
            try:
                value = int(args[2])
                if value < 0: raise ValueError
            except ValueError: return '(error) ERR value is not an integer or out of range'
            self.maxmemory = value; self._evict(); return 'OK'
        if command == 'EXPIRE':
            try: seconds = int(args[1])
            except ValueError: return '(error) ERR value is not an integer or out of range'
            entry = self.data.get(args[0])
            if not entry: return '(integer) 0'
            if seconds <= 0: self._delete(entry); return '(integer) 1'
            self.expirations.remove(entry); entry.expire_at = self.clock() + seconds
            self.expirations.push(entry); return '(integer) 1'
        if command == 'TTL':
            entry = self.data.get(args[0])
            if not entry: return '(integer) -2'
            if entry.expire_at is None: return '(integer) -1'
            return f'(integer) {max(0, int(entry.expire_at - self.clock()))}'

def main():
    redis = MiniRedis()
    while True:
        try: line = input('mini-redis> ')
        except (EOFError, KeyboardInterrupt): print(); break
        if line.strip().lower() in ('exit', 'quit'): break
        result = redis.execute(line)
        if result: print(result)

if __name__ == '__main__': main()

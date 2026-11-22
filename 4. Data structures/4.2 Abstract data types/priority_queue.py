class PriorityQueue:
    def __init__(self):
        self._items = []

    def __len__(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0

    def peek(self):
        if self.is_empty():
            raise IndexError("очередь пуста")
        return self._items[-1][1]

    def pop(self):
        if self.is_empty():
            raise IndexError("очередь пуста")
        return self._items.pop()[1]

    def push(self, item, priority):
        i = 0
        while i < len(self._items) and self._items[i][0] > priority:
            i += 1
        self._items.insert(i, (priority, item))
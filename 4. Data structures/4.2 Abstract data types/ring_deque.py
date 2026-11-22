class Deque:
    def __init__(self):
        self._data = [None] * 4
        self._head = 0
        self._size = 0

    @property
    def capacity(self):
        return len(self._data)

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def _grow(self):
        new_data = [None] * (2 * len(self._data))
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % len(self._data)]
        self._data = new_data
        self._head = 0

    def push_back(self, item):
        if self._size == len(self._data):
            self._grow()
        self._data[(self._head + self._size) % len(self._data)] = item
        self._size += 1

    def push_front(self, item):
        if self._size == len(self._data):
            self._grow()
        self._head = (self._head - 1) % len(self._data)
        self._data[self._head] = item
        self._size += 1

    def pop_back(self):
        if self._size == 0:
            raise IndexError("дек пуст")
        self._size -= 1
        index = (self._head + self._size) % len(self._data)
        item = self._data[index]
        self._data[index] = None
        return item

    def pop_front(self):
        if self._size == 0:
            raise IndexError("дек пуст")
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        return item

    def front(self):
        if self._size == 0:
            raise IndexError("дек пуст")
        return self._data[self._head]

    def back(self):
        if self._size == 0:
            raise IndexError("дек пуст")
        index = (self._head + self._size - 1) % len(self._data)
        return self._data[index]

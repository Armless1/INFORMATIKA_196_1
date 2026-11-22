class DynamicArray:
    def __init__(self):
        self._data = [None] * 4
        self._size = 0

    @property
    def capacity(self):
        return len(self._data)

    def append(self, item):
        if self._size == len(self._data):
            new_data = [None] * (2 * len(self._data))
            for i in range(self._size):
                new_data[i] = self._data[i]
            self._data = new_data
        self._data[self._size] = item
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("массив пуст")
        self._size -= 1
        item = self._data[self._size]
        self._data[self._size] = None
        return item

    def __getitem__(self, i):
        if i < 0 or i >= self._size:
            raise IndexError("нет такого индекса")
        return self._data[i]

    def __setitem__(self, i, x):
        if i < 0 or i >= self._size:
            raise IndexError("нет такого индекса")
        self._data[i] = x

    def __len__(self):
        return self._size
import heapq


class MinHeap:
    def __init__(self):
        self.data = []

    def push(self, value):
        heapq.heappush(self.data, value)

    def pop(self):
        return heapq.heappop(self.data)

    def peek(self):
        return self.data[0]

    def __len__(self):
        return len(self.data)

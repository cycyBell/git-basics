import collections

class Queue:
    def __init__(self):
        self._queue = collections.deque()

    def __len__(self):
        return len(self._queue)
    
    def __iter__(self):
        while len(self) > 0:
            yield self.dequeue()

    def enqueue(self, item):
        self._queue.append(item)

    def dequeue(self):
        return self._queue.popleft()

    def peek(self):
        return self._queue[0]

    def is_empty(self):
        return not self._queue
    
class Stack(Queue):
    def dequeue(self):
        return self._queue.pop()
    

    
    
if __name__ == "__main__":
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)

    print(q.dequeue())  # Output: 1
    print(q.peek())     # Output: 2
    print(q.is_empty()) # Output: False
    print(q.size())     # Output: 2 
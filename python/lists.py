from collections import deque

queue = deque([1, 2, 3])
queue.append(4)
print(queue)  # Output: deque([1, 2, 3, 4])
queue.popleft() 
print(queue)  # Output: deque([2, 3, 4])
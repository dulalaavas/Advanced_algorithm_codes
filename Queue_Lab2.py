"""
Circular Queue Implementation using Array
Course: Data Structures Lab
Lab 2: Circular queue with modulo operator

Operations implemented:
    enqueue() - Add element at rear (wraps around)
    dequeue() - Remove element from front (wraps around)
    isFull()  - Check if all slots are occupied
    isEmpty() - Check if queue is empty

Circular queue solves the memory wastage problem of linear queue.
The rear pointer wraps to index 0 using modulo operator (%).
Freed spaces at the front are reused.
"""

class CircularQueue:
    def __init__(self, capacity=5):
        """Initialize circular queue with given capacity"""
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    def enqueue(self, item):
        """Add item at rear position. Returns True if successful."""
        if self.isFull():
            print("Queue full. Cannot enqueue", item)
            return False
        if self.isEmpty():
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = item
        return True

    def dequeue(self):
        """Remove and return item from front."""
        if self.isEmpty():
            print("Queue empty. Cannot dequeue.")
            return None
        item = self.queue[self.front]
        self.queue[self.front] = None
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return item

    def isFull(self):
        """Return True if next position after rear is front."""
        return (self.rear + 1) % self.capacity == self.front

    def isEmpty(self):
        """Return True if no elements present."""
        return self.front == -1

    def display(self):
        """Print queue elements from front to rear."""
        if self.isEmpty():
            print("Queue: empty")
            return
        print("Queue (front to rear):")
        i = self.front
        while True:
            print("  [{}] {}".format(i, self.queue[i]))
            if i == self.rear:
                break
            i = (i + 1) % self.capacity
        print("Front:", self.front, "Rear:", self.rear)


# Test code showing reuse of spaces
if __name__ == "__main__":
    q = CircularQueue(5)
    print("Enqueue 10, 20, 30, 40, 50:")
    for val in [10, 20, 30, 40, 50]:
        q.enqueue(val)
    q.display()

    print("\nDequeue two elements:")
    q.dequeue()
    q.dequeue()
    q.display()

    print("\nEnqueue 60, 70 (reuses empty spaces):")
    q.enqueue(60)
    q.enqueue(70)
    q.display()
    print("Freed spaces at indices 0 and 1 are now reused.")
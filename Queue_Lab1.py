"""
Linear Queue Implementation using Array
Course: Data Structures Lab
Lab 1: Linear queue with fixed-size array

Operations implemented:
    enqueue() - Add element at rear
    dequeue() - Remove element from front
    isFull()  - Check if queue has reached capacity
    isEmpty() - Check if queue is empty

Limitation:
    Static array cannot reuse empty spaces at the front
    after deletions. Once rear reaches capacity,
    no more elements can be inserted even if front
    spaces are empty.
"""

class LinearQueue:
    def __init__(self, capacity=5):
        """Initialize queue with given capacity"""
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    def enqueue(self, item):
        """Add item at rear. Returns True if successful."""
        if self.isFull():
            print("Queue full. Cannot enqueue", item)
            return False
        self.rear = self.rear + 1
        self.queue[self.rear] = item
        self.count = self.count + 1
        return True

    def dequeue(self):
        """Remove and return item from front."""
        if self.isEmpty():
            print("Queue empty. Cannot dequeue.")
            return None
        item = self.queue[self.front]
        self.queue[self.front] = None
        self.front = self.front + 1
        self.count = self.count - 1
        if self.isEmpty():
            self.front = 0
            self.rear = -1
        return item

    def isFull(self):
        """Return True if rear has reached capacity limit."""
        return self.rear == self.capacity - 1

    def isEmpty(self):
        """Return True if no elements in queue."""
        return self.count == 0

    def display(self):
        """Print queue from front to rear."""
        if self.isEmpty():
            print("Queue: empty")
            return
        print("Queue (front to rear):")
        for i in range(self.front, self.rear + 1):
            print("  [{}] {}".format(i, self.queue[i]))
        print("Front index:", self.front, "Rear index:", self.rear)


# Test code showing limitation
if __name__ == "__main__":
    q = LinearQueue(5)
    print("Enqueue 10, 20, 30, 40, 50:")
    for val in [10, 20, 30, 40, 50]:
        q.enqueue(val)
    q.display()

    print("\nDequeue two elements:")
    q.dequeue()
    q.dequeue()
    q.display()

    print("\nAttempt to enqueue 60:")
    print("isFull():", q.isFull())
    q.enqueue(60)  # Fails due to static limitation
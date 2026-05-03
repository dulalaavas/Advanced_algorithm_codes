"""
Double-Ended Queue (Deque) Implementation using Array
Course: Data Structures Lab
Lab 4: Deque with insert and delete operations at both ends

Operations implemented:
    insertFront()  - Add element at the front
    insertRear()   - Add element at the rear
    deleteFront()  - Remove element from the front
    deleteRear()   - Remove element from the rear
    getFront()     - View front element
    getRear()      - View rear element
    isEmpty()      - Check if deque is empty
    isFull()       - Check if deque has reached capacity

How Deque can act as both Stack and Queue:
    As Stack (LIFO):
        Use insertRear() as push, deleteRear() as pop
        Or use insertFront() as push, deleteFront() as pop

    As Queue (FIFO):
        Use insertRear() as enqueue, deleteFront() as dequeue
        Or use insertFront() as enqueue, deleteRear() as dequeue
"""

class Deque:
    def __init__(self, capacity=10):
        """Initialize deque with given capacity"""
        self.capacity = capacity
        self.arr = [None] * capacity
        self.front = -1
        self.rear = -1
        self.size = 0

    def insertFront(self, item):
        """Insert element at front position. Returns True if successful."""
        if self.isFull():
            print("Deque full. Cannot insert at front.")
            return False
        if self.isEmpty():
            self.front = 0
            self.rear = 0
        else:
            self.front = (self.front - 1 + self.capacity) % self.capacity
        self.arr[self.front] = item
        self.size = self.size + 1
        return True

    def insertRear(self, item):
        """Insert element at rear position. Returns True if successful."""
        if self.isFull():
            print("Deque full. Cannot insert at rear.")
            return False
        if self.isEmpty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.arr[self.rear] = item
        self.size = self.size + 1
        return True

    def deleteFront(self):
        """Remove and return element from front."""
        if self.isEmpty():
            print("Deque empty. Cannot delete from front.")
            return None
        item = self.arr[self.front]
        self.arr[self.front] = None
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        self.size = self.size - 1
        return item

    def deleteRear(self):
        """Remove and return element from rear."""
        if self.isEmpty():
            print("Deque empty. Cannot delete from rear.")
            return None
        item = self.arr[self.rear]
        self.arr[self.rear] = None
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.rear = (self.rear - 1 + self.capacity) % self.capacity
        self.size = self.size - 1
        return item

    def getFront(self):
        """Return front element without removing."""
        if self.isEmpty():
            print("Deque empty.")
            return None
        return self.arr[self.front]

    def getRear(self):
        """Return rear element without removing."""
        if self.isEmpty():
            print("Deque empty.")
            return None
        return self.arr[self.rear]

    def isEmpty(self):
        """Return True if deque has no elements."""
        return self.size == 0

    def isFull(self):
        """Return True if deque reached capacity."""
        return self.size == self.capacity

    def display(self):
        """Print deque from front to rear."""
        if self.isEmpty():
            print("Deque: empty")
            return
        print("Deque (front to rear):")
        i = self.front
        while True:
            print("  [{}] {}".format(i, self.arr[i]))
            if i == self.rear:
                break
            i = (i + 1) % self.capacity


# Test code demonstrating stack and queue behaviour
if __name__ == "__main__":
    dq = Deque(10)

    print("Deque as Stack (using rear operations):")
    dq.insertRear("A")
    dq.insertRear("B")
    dq.insertRear("C")
    dq.display()
    print("Pop (deleteRear):", dq.deleteRear())  # C removed (LIFO)
    print("Pop (deleteRear):", dq.deleteRear())  # B removed

    print("\nDeque as Queue (rear insert, front delete):")
    dq.insertRear("X")
    dq.insertRear("Y")
    dq.insertRear("Z")
    dq.display()
    print("Dequeue (deleteFront):", dq.deleteFront())  # X removed (FIFO)
    print("Dequeue (deleteFront):", dq.deleteFront())  # Y removed
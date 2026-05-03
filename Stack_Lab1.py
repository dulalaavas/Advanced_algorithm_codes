"""
Stack Implementation using Array
Course: Data Structures Lab
Lab 1: Implement stack using array with five primitive operations

Operations implemented:
    push()    - Add an element to the top
    pop()     - Remove and return the top element
    peek()    - View top element without removing
    isEmpty() - Check if stack has no elements
    isFull()  - Check if stack has reached capacity
"""

class Stack:
    def __init__(self, capacity=10):
        """Initialize stack with given capacity"""
        self.capacity = capacity
        self.arr = [None] * capacity
        self.top = -1

    def push(self, item):
        """Push item onto stack. Returns True if successful."""
        if self.isFull():
            print("Error: Stack overflow")
            return False
        self.top = self.top + 1
        self.arr[self.top] = item
        return True

    def pop(self):
        """Pop item from stack. Returns None if empty."""
        if self.isEmpty():
            print("Error: Stack underflow")
            return None
        item = self.arr[self.top]
        self.arr[self.top] = None
        self.top = self.top - 1
        return item

    def peek(self):
        """Return top item without removing it."""
        if self.isEmpty():
            print("Error: Stack is empty")
            return None
        return self.arr[self.top]

    def isEmpty(self):
        """Return True if stack is empty."""
        return self.top == -1

    def isFull(self):
        """Return True if stack is full."""
        return self.top == self.capacity - 1

    def size(self):
        """Return number of elements in stack."""
        return self.top + 1

    def display(self):
        """Print stack from top to bottom."""
        if self.isEmpty():
            print("Stack: empty")
            return
        print("Stack (top to bottom):")
        for i in range(self.top, -1, -1):
            print("  [{}] {}".format(i, self.arr[i]))


# Test code
if __name__ == "__main__":
    s = Stack(5)
    print("Pushing 10, 20, 30:")
    s.push(10)
    s.push(20)
    s.push(30)
    s.display()

    print("\nPeek:", s.peek())

    print("\nPop:", s.pop())
    s.display()

    print("\nIs empty?", s.isEmpty())
    print("Is full?", s.isFull())
    print("Size:", s.size())
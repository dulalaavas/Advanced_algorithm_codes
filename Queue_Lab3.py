"""
Priority Queue Implementation using Array
Course: Data Structures Lab
Lab 3: Priority queue where higher value means higher priority

Operations implemented:
    enqueue() - Add element with a priority
    dequeue() - Remove element with highest priority
    peek()    - View highest priority element
    isEmpty() - Check if queue is empty
    isFull()  - Check if queue has reached capacity

For equal priorities, FIFO rule is followed.
The element inserted first among same priority is removed first.

Real-world applications:
    Hospital emergency room triage
    CPU task scheduling in operating systems
    Network packet routing with QoS
"""

class PriorityQueue:
    def __init__(self, capacity=10):
        """Initialize priority queue with given capacity"""
        self.capacity = capacity
        self.queue = []  # Each item is a tuple (data, priority)

    def enqueue(self, data, priority):
        """Add element with its priority. Higher number = higher priority."""
        if self.isFull():
            print("Queue full. Cannot enqueue", data)
            return False

        item = (data, priority)
        # Find correct position by comparing priorities
        index = 0
        while index < len(self.queue):
            if priority > self.queue[index][1]:
                break
            index = index + 1
        self.queue.insert(index, item)
        return True

    def dequeue(self):
        """Remove and return element with highest priority."""
        if self.isEmpty():
            print("Queue empty. Cannot dequeue.")
            return None
        item = self.queue.pop(0)
        return item[0]

    def peek(self):
        """View highest priority element without removing."""
        if self.isEmpty():
            print("Queue empty.")
            return None
        return self.queue[0][0]

    def isEmpty(self):
        """Return True if no elements present."""
        return len(self.queue) == 0

    def isFull(self):
        """Return True if queue reached capacity."""
        return len(self.queue) == self.capacity

    def display(self):
        """Print all elements with priorities."""
        if self.isEmpty():
            print("Queue: empty")
            return
        print("Priority Queue (highest first):")
        print("  Data          Priority")
        print("  ----------    --------")
        for item in self.queue:
            print("  {:<12}  {}".format(item[0], item[1]))


# Hospital ER scenario test
if __name__ == "__main__":
    pq = PriorityQueue(10)

    print("Hospital Emergency Room Triage")
    print("Priority: 5 = Critical, 3 = Urgent, 1 = Non-urgent")
    print()

    pq.enqueue("John - Sprained ankle", 1)
    pq.enqueue("Mary - Heart attack", 5)
    pq.enqueue("Tom - Fever", 1)
    pq.enqueue("Lisa - Stroke symptoms", 5)
    pq.enqueue("Bob - Fracture", 3)

    pq.display()
    print()

    print("Treating patients in order:")
    print("  1st:", pq.dequeue())  # Mary (priority 5, came first)
    print("  2nd:", pq.dequeue())  # Lisa (priority 5, came second - FIFO)
    print("  3rd:", pq.dequeue())  # Bob (priority 3)
    print("  4th:", pq.dequeue())  # John (priority 1, came first)
    print("  5th:", pq.dequeue())  # Tom (priority 1, came second - FIFO)
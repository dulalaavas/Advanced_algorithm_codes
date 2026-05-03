"""
Printer Spooler Simulation using Circular Queue
Course: Data Structures Lab
Lab 5: Simulating a shared printer in a university library

Problem:
    50 students share one high-speed printer.
    The printer processes jobs in the exact order received (FIFO).
    A linear queue has memory wastage after deletions.
    This implementation uses a circular queue to solve that.

Features:
    submitJob()   - Add a print job to queue
    processJob()  - Print the next job in queue
    viewNextJob() - See which job prints next
    queueStatus() - Display all pending jobs
"""

class PrintJob:
    """Represents a single print job"""
    def __init__(self, job_id, student, document, pages):
        self.job_id = job_id
        self.student = student
        self.document = document
        self.pages = pages

    def __str__(self):
        return "Job#{}: {} | {} | {} pages".format(
            self.job_id, self.student, self.document, self.pages
        )


class PrinterSpooler:
    """Manages print jobs using a circular queue"""
    def __init__(self, capacity=50):
        """Initialize spooler for given number of students"""
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1
        self.job_counter = 0

    def submitJob(self, student, document, pages):
        """Add a new print job to the queue. Returns True if accepted."""
        if self.isFull():
            print("Spooler full. Cannot accept job from", student)
            return False
        self.job_counter = self.job_counter + 1
        job = PrintJob(self.job_counter, student, document, pages)

        if self.isEmpty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = job
        print("Accepted:", job)
        return True

    def processJob(self):
        """Print the next job in queue."""
        if self.isEmpty():
            print("No jobs to process.")
            return None
        job = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        print("Printing:", job)
        print("Estimated time:", job.pages * 2, "seconds")
        return job

    def viewNextJob(self):
        """Show next job without removing it."""
        if self.isEmpty():
            print("No pending jobs.")
            return None
        print("Next:", self.queue[self.front])
        return self.queue[self.front]

    def queueStatus(self):
        """Display all pending print jobs."""
        if self.isEmpty():
            print("\nPrint Queue: empty")
            return
        count = self.count()
        print("\nPending jobs:", count)
        print("-" * 50)
        i = self.front
        pos = 1
        while True:
            marker = " <-- next" if pos == 1 else ""
            print("{}. {}{}".format(pos, self.queue[i], marker))
            if i == self.rear:
                break
            i = (i + 1) % self.capacity
            pos = pos + 1

    def count(self):
        """Return number of pending jobs."""
        if self.isEmpty():
            return 0
        if self.rear >= self.front:
            return self.rear - self.front + 1
        return self.capacity - self.front + self.rear + 1

    def isEmpty(self):
        return self.front == -1

    def isFull(self):
        return (self.rear + 1) % self.capacity == self.front


# Library scenario simulation
if __name__ == "__main__":
    spooler = PrinterSpooler(50)

    print("University Library Printer Spooler")
    print("Students sharing one printer")
    print()

    # Students submit their documents
    spooler.submitJob("Alice", "thesis.pdf", 30)
    spooler.submitJob("Bob", "assignment.docx", 5)
    spooler.submitJob("Charlie", "report.pdf", 12)
    spooler.submitJob("Diana", "form.pdf", 2)
    spooler.submitJob("Eve", "presentation.pptx", 15)

    spooler.queueStatus()

    print("\nProcessing jobs:")
    spooler.processJob()
    spooler.processJob()

    print("\nAfter two jobs completed:")
    spooler.queueStatus()

    spooler.viewNextJob()

    # More students arrive later
    print("\nNew students arriving:")
    spooler.submitJob("Frank", "essay.pdf", 4)
    spooler.submitJob("Grace", "cv.docx", 1)

    spooler.queueStatus()

    print("\nProcessing remaining jobs:")
    while not spooler.isEmpty():
        spooler.processJob()
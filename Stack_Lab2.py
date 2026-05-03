"""
Browser History Simulation using Stack
Course: Data Structures Lab
Lab 2: Web browser back button using stack (array-based)

This program simulates a web browser's back button.
Visited URLs are pushed onto a stack.
Clicking 'back' pops the current page and shows the previous one.

Operations used:
    push()  implemented as visitPage()
    pop()   implemented as goBack()
    peek()  implemented as currentPage()
    isEmpty()
"""

class BrowserHistory:
    def __init__(self, capacity=10):
        """Initialize browser history with fixed capacity"""
        self.capacity = capacity
        self.stack = [None] * capacity
        self.top = -1

    def visitPage(self, url):
        """Navigate to a new page. Push URL onto history stack."""
        if self.isFull():
            print("History full. Cannot visit", url)
            return False
        self.top = self.top + 1
        self.stack[self.top] = url
        print("Visited:", url)
        return True

    def goBack(self):
        """Go back to previous page. Pop current page from stack."""
        if self.isEmpty():
            print("Cannot go back. No history.")
            return None
        old_page = self.stack[self.top]
        self.stack[self.top] = None
        self.top = self.top - 1
        if self.top >= 0:
            print("Went back. Now at:", self.stack[self.top])
        else:
            print("Went back. Now at home page.")
        return old_page

    def currentPage(self):
        """Show current page without removing from history."""
        if self.isEmpty():
            print("No current page.")
            return None
        return self.stack[self.top]

    def isEmpty(self):
        """Check if history is empty."""
        return self.top == -1

    def isFull(self):
        """Check if history has reached capacity."""
        return self.top == self.capacity - 1

    def showHistory(self):
        """Display full browsing history."""
        if self.isEmpty():
            print("No history.")
            return
        print("History (most recent first):")
        for i in range(self.top, -1, -1):
            marker = "  <-- current" if i == self.top else ""
            print("  ", self.stack[i], marker)


# Test code
if __name__ == "__main__":
    bh = BrowserHistory(10)
    print("Test case: Visit A, B, C, go back twice, check current page each time")
    bh.visitPage("Page A")
    bh.visitPage("Page B")
    bh.visitPage("Page C")
    bh.showHistory()

    bh.goBack()
    print("Current page:", bh.currentPage())  # Expected: Page B

    bh.goBack()
    print("Current page:", bh.currentPage())  # Expected: Page A
class Node:
	def __init__(self, data):
		self.data = data
		self.next = None


class CircularLinkedList:
	def __init__(self):
		self.tail = None

	def is_empty(self):
		return self.tail is None

	def append(self, data):
		new_node = Node(data)

		if self.tail is None:
			self.tail = new_node
			new_node.next = new_node
			return

		new_node.next = self.tail.next
		self.tail.next = new_node
		self.tail = new_node

	def delete(self, key):
		if self.tail is None:
			return False

		curr = self.tail.next
		prev = self.tail

		while True:
			if curr.data == key:
				if curr == prev:
					self.tail = None
				else:
					prev.next = curr.next
					if curr == self.tail:
						self.tail = prev
				return True

			prev = curr
			curr = curr.next

			if curr == self.tail.next:
				break

		return False

	def search(self, key):
		if self.tail is None:
			return False

		curr = self.tail.next
		while True:
			if curr.data == key:
				return True
			curr = curr.next
			if curr == self.tail.next:
				break

		return False

	def to_list(self):
		result = []
		if self.tail is None:
			return result

		curr = self.tail.next
		while True:
			result.append(curr.data)
			curr = curr.next
			if curr == self.tail.next:
				break

		return result

	def display(self):
		if self.tail is None:
			print("List is empty")
			return

		curr = self.tail.next
		while True:
			print(curr.data, end=" -> ")
			curr = curr.next
			if curr == self.tail.next:
				break
		print("(back to head)")


if __name__ == "__main__":
	cll = CircularLinkedList()

	cll.append(10)
	cll.append(20)
	cll.append(30)

	cll.display()
	print("Search 20:", cll.search(20))
	print("Delete 20:", cll.delete(20))
	cll.display()

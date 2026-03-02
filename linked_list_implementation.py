class Node:
    """Node in a linked list"""
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    """Singly linked list"""
    def __init__(self):
        self.head = None
    def append(self, data):
        """Add node to end of list"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return 
        current = self.head                                                                                 
        while current.next:
            current = current.next
        current.next = new_node
    def prepend(self, data):
        """Add node to beginning of list"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def delete(self, data):
        """Delete first node with given data"""
        if not self.head:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
    def search(self, data):
        """Search for node with given data"""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    def __str__(self):
        """String representation"""
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        return " -> ".join(values)
# Usage
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.prepend(0)
print(ll) # 0 -> 1 -> 2 -> 3
ll.delete(2)
print(ll) # 0 -> 1 -> 3
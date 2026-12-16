
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        if self.head is None:
            return True
        else:
            return False

    def insert_first(self, new_data):
        if self.isEmpty():
            self.head = Node(new_data)
            self.head.next = None
            self.head.data = new_data
        else:
            new_node = Node(new_data)
            new_node.next = self.head
            self.head = new_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    def traverse(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def count(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

    def is_found(self, value):
        current = self.head
        while current is not None:
            if current.data == value:
                return True
            current = current.next
        return False
# Testing
my_list = LinkedList()

print(my_list.isEmpty())  # True

my_list.head = Node(10)

print(my_list.isEmpty())  # False

my_list.insert_first(20)
my_list.insert_first(30)

my_list.display()
my_list.traverse()
print(my_list.count())  # 3
print(my_list.is_found(20))  # True
print(my_list.is_found(40))  # False
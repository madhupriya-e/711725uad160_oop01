
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def __len__(self):
        count = 0
        current = self.head

        while current:
            count += 1
            current = current.next

        return count

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next

    def __contains__(self, value):
        for item in self:
            if item == value:
                return True
        return False

    def __repr__(self):
        if self.head is None:
            return "empty"

        values = []
        current = self.head

        while current:
            values.append(str(current.value))
            current = current.next

        return " -> ".join(values)


lst = LinkedList()
print(lst)

for v in [1, 2, 3]:
    lst.append(v)

print(lst)
print(len(lst), 2 in lst, 9 in lst)
print([v * 10 for v in lst])

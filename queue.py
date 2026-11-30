class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new

    # Keep display at the same indentation as insert
    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end="  ")
            temp = temp.next

        print("None")
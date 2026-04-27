#****Singly Linked list ****


class Node:
    def __init__(self, item = None, next=None):
        self.item = item
        self.next = next

class SLL:
    def __init__(self , start=None):
        self.start = start

    def is_empty(self):
        return self.start==None

    def insert_at_start(self,data):
        n=Node(data, self.start)
        self.start =n

    def insert_at_last(self,data):
        n =Node(data)
        if not self.is_empty():
            tem = self.start
            while tem.next is not None:
                tem = tem.next
            tem.next=n
        else:
            self.start=n
    def search(self,data):
        tem = self.start
        while tem is not None:
            if tem.item ==data:
                return tem
            tem = tem.next
        return None
    def insert_after(self,tem,data):
        if tem is not None:
            n=Node(data,tem.next)
            tem.next = n
    def print_list(self):
        temp = self.start
        while temp is None:
            print(temp.item,end='')
            temp=temp.next

#driver code
mylist=SLL()
mylist.insert_at_start(20)
mylist.insert_at_last(21)
mylist.print_list()
print()
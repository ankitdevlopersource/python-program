# Dfine a class Node to Describe a node of a doubly linked list.
class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev = prev
        self.item=item
        self.next=next

class DLL:
    def __init__(self,start=None):
        self.start =start

    def is_empty(self):
        return self.start==None
    def insert_at_start(self,data):
        n = Node(None,data,self.start)
        if not self.is_empty():
            self.start.prev=n
        self.start=n
    def insert_at_last(self,data):
        temp = self.start
        if self.start!=None:
            while temp.next!=None:
                temp = temp.next

        n = Node(temp,data,None)
        if temp ==None:
            self.start =n
        else:
            temp.next=n

    def search(self,data):
        temp =self.start
        while temp is not None:
            if temp.item == data:
                return temp
            temp =temp.next
        return None
    def insert_after(self,temp,data):
        if temp is not None:
            n=Node(temp,data,temp.next)
            if temp.next is not None:
                temp.next.prev=n
            temp.next=n
    def print_list(self):
        temp = self.start
        while temp is not None:
            print(temp.item,end=' ')
            temp=temp.next
    def delete_first(self):
        if self.start is not None:
            self.start=self.start.next
            if self.start is not None:
                self.start.prev = None
    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next is None:
            self.start =None
        else:
            temp=self.start
            while temp.next is not None:
                temp =temp.next
            temp.prev.next=None
    def delete_item(self,data):
        if self.start is None:
            return
        temp = self.start
        while temp:
            if temp.item == data:
                if temp.prev:
                    temp.prev.next = temp.next
                else: # Deleting the first item
                    self.start = temp.next
                if temp.next:
                    temp.next.prev = temp.prev
                return # Exit after finding and deleting
            temp = temp.next
            
    def __iter__(self):
        return DLLIterator(self)
        
class DLLIterator:
    def __init__(self, dll_list):
        self.current = dll_list.start
    
    def __iter__(self):
        return self

    def __next__(self):
        if not self.current:
            raise StopIteration
        data = self.current.item
        self.current = self.current.next
        return data

mylist = DLL()
mylist.insert_at_start(11)
mylist.insert_at_last(23)
mylist.insert_after(mylist.search(11),15)
for x in mylist:
    print(x,end=' ')
print()       

                    







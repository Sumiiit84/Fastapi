class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class LinckedList:
    def __init__(self):
        self.head = None
    
    def insert(self, data):
        t1 = Node(data)
        if self.head is None:
            self.head = t1
        else:
            t2 = self.head
            while t2.next is not None:
                t2 = t2.next
            
            t2.next = t1
    
    def display(self):
        temp = self.head
        while temp != None:
            print(temp.data , end=' -> ')
            temp = temp.next
    
    def length(self):
        temp = self.head
        count = 0
        while temp != None:
            count += 1
            temp = temp.next
        return count
    
    def insert_pos(self, data, pos):
        temp = Node(data)
        if pos > self.length():
            print("There is a no position")
            return
        elif pos == 1:
            temp.next = self.head
            self.head = temp
            return
        else:
            t1 = self.head
            for i in range(pos - 2):
                t1 = t1.next
            temp.next =t1.next
            t1.next = temp
            return
    
    def middle(self):
        slow = self.head 
        fast = self.head
        
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
        print("\n middle value is :- ", slow.data)
        
    def delete(self, data):
        temp = self.head 
        if temp.data == data:
            self.head = self.head.next
            del temp
            return
        else:
            prev = self.head
            while temp != None:
                if temp.data == data:
                    prev.next = temp.next
                    del temp
                    return
                else:
                    prev = temp
                    temp = temp.next
                    
            return 
                
    def reverse(self):
        prev = None
        current = self.head

        while current != None:
            next_node = current.next

            current.next = prev

            prev = current
            current = next_node

        self.head = prev
    
    def pair_sum(self):
        temp = self.head

        while temp != None and temp.next != None:
            total = temp.data + temp.next.data
            print(f"{temp.data} + {temp.next.data} = {total}")

            temp = temp.next
            
obj = LinckedList()
obj.insert(10)
obj.insert(20)
obj.insert(30)
obj.insert(40)
obj.insert(50)
obj.pair_sum()
obj.display()

        
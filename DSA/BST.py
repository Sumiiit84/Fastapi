#BST
class Node:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None
        
class BST:
    cnt = 0
    sums = 0
    def __init__(self):
        self.root = None
        
    def insert(self, data):
        temp = Node(data)
        if self.root is None:
            self.root = temp
            return
        
        t1 = self.root
        while t1 is not None:
            if temp.data < t1.data:
                if t1.left is None:
                    t1.left = temp
                    return
                else:
                    t1 = t1.left
            elif temp.data > t1.data:
                if t1.right is None:
                    t1.right = temp
                    return
                else:
                    t1 = t1.right
            else:
                return
    
    def level_order(self, root):
        if root is None:
            print("Tree is empty")
            return

        queue = []
        front = 0
        level = 1

        queue.append(root)

        while front < len(queue):

            count = len(queue) - front

            print("Level", level, ":", count, "nodes")

            for i in range(count):

                current = queue[front]
                front += 1

                print(current.data, end=" ")

                if current.left is not None:
                    queue.append(current.left)

                if current.right is not None:
                    queue.append(current.right)

            print()
            level += 1
    def min_max(self, root):
        while root.left is not None:
            root = root.left
        print(root.data)
        temp = self.root
        while temp.right is not None:
            temp = temp.right
        print(temp.data)
    
    def count(self, rt):
        if rt is None:
            return 
        else:
            self.count(rt.left)
            self.cnt+=1
            self.count(rt.right)
        return self.cnt
    
    def average(self, rt):
        if rt is None:
            return 0

        return (self.average(rt.left) +
            rt.data +
            self.average(rt.right))
            
        
        
    def succ(self, root):
        temp = root.right
        while temp.left is not None:
            temp = temp.left
        return temp
    
    def delete(self, root , val):
        if root is None:
            return None
         
        if val < root.data:
            root.left = self.delete(root.left , val)
            
        elif val > root.data:
            root.right = self.delete(root.right , val)
            
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            s = self.succ(root)
            root.data = s.data
            root.right = self.delete(root.right, s.data)
        return root
                
                
                    
    def inorder(self, root):
        if root is None:
            return None
        else:
            self.inorder(root.left)
            print(root.data , end=" ")
            self.inorder(root.right)
            
    def counts_above(self, rt, val):
        if rt is None:
            return 0

        count = 0

        if rt.data > val:
            count = 1

        return (self.counts_above(rt.left, val) +
            count +
            self.counts_above(rt.right, val))
            
            

obj = BST()
obj.insert(100)
obj.insert(30)
obj.insert(75)
obj.insert(25)
obj.insert(31)
obj.insert(70)
obj.insert(80)
obj.insert(50)
print("Level Order Traversal:")
obj.level_order(obj.root)

        
        
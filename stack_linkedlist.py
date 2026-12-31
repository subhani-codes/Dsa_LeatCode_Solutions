class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class stack:
   def __init__(self):
        self.top = None
        self.count =0

   def push(self,data):
      new_node = Node(data)
      new_node.next = self.top
      self.top = new_node 
      self.count += 1

   def pop(self):
      if self.top is None:
         return None
      data = self.top.data
      self.top = self.top.next
      self.count -= 1
      return data

   def peek(self):
      if self.top is None:
         return None
      return self.top.data

   def is_empty(self):
      return self.top is None

   def size(self):
      return self.count

   def display(self):
      current = self.top
      while current:
         print(current.data, end=" -> ")
         current = current.next
      print("None")

   def reverse(self):
      a = None
      b = self.top
      while b is not None:
         c = b.next
         b.next = a
         a = b
         b = c
      self.top = a
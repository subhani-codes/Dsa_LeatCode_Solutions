class minimumStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def addValue(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def removeTopValue(self) -> int:
        removed = self.stack.pop()
        if self.min_stack and removed == self.min_stack[-1]:
            self.min_stack.pop()
        return removed

    def getTopValue(self) -> int:
        return self.stack[-1]

    def getMinimumValue(self) -> int:
        return self.min_stack[-1]
        
# ob = minimumStack()
# minstack = []
# t = int(input())

# for _ in range(t):
#     n = int(input())
    
#     for j in range(n):
        
#         command = input().split(" ")
#         if command[0] == "push":
#             ob.addValue(command[1])
#             if int(command[1]) < minstack[-1] or len(minstack) ==0:
#                 minstack.append(int(command[1]))

#         elif command[0]== "pop":
#             val = ob.removeTopValue()
#             minstack.remove(val)
            
#         elif command[0] == "getMin":
#             ob.getMinimumValue()
#         else:
#             ob.getTopValue()
        
    

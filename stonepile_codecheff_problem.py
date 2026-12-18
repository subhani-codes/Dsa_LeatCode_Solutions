from collections import deque

class stone_pile:
    
    def __init__(self,stack):
        self.stack = stack
        if len(stack)==1:
            print(1,"",stack[0])
            
    def shift(self,stack):
        top = dq.popleft()
        dq.append(top)
    def throwout(self,stack):
        dq.popleft()
     
            
    def aman(self,stack):
        self.shift(stack)
        self.throwout(stack)
        if len(dq)==1:
            print(1,'',dq[0])
            
            
    def akshat(self,stack):
        self.shift(stack)
        self.shift(stack)
        self.throwout(stack)
        if len(dq)==1:
            print(0,'',dq[0])


t = int(input())
for k in range(t):
    i = int(input())
    dq = deque(map(int,input().split()))
    ob = stone_pile(dq)
    while len(ob.stack)!=1:
        ob.aman(dq)
        if len(ob.stack)==1:
            break
            
        ob.akshat(dq)
        
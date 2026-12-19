from collections import deque

def oprations(k,dq):
    for i in range(k):
        j = dq.popleft()
        dq.append(j)
    print(*dq)
    # for i in dq:
    #     print(i,end=" ")
    # print()
    
t = int(input())
for j in range(t):
    n ,k = map(int,input().split())
    
    dq = deque(map(int,input().split()))
    oprations(k,dq)
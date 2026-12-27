# from collections import deque
# def opration(dq,k):
    
    # temp = deque()
    # for i in range(k):
    #     temp.append(dq.popleft())
      
    # while dq :
    #     print(max(temp),end=" ")
    #     temp.append(dq.popleft())
    #     temp.popleft()
    # print(max(temp),end=" ")
    # print()
    # windo = deque()
    # out = ""
    # for x in dq:
    #     windo.append(x)
    #     if len(windo) > k:
    #         windo.popleft()
    #     if len(windo)==k:
    #         out += " "+ str(max(windo))
    # print(out)
    
from collections import deque


def opration(dq, k):
    windo = deque()  
    out = []

    for i, x in enumerate(dq):
      
        while windo and windo[0] <= i - k:
            windo.popleft()

        while windo and dq[windo[-1]] <= x:
            windo.pop()

       
        windo.append(i)
        
        if i >= k - 1:
            out.append(str(dq[windo[0]]))

    print(" ".join(out))
        
    
t = int(input())
for _ in range(t):
    n, k = map(int,input().split())
    dq = deque(map(int,input().split()))
   
    opration(dq,k)
    
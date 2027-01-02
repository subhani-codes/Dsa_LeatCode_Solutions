# cook your dish here
def max_water(l):
    m =0
    stack =[]
    for a in l:
        if not stack or a< stack[0]:
            stack.append(a)
        else:
            current=0
            while stack :
                current += stack[0]- stack.pop()
            if m < current:
                m = current
            stack.append(a)
    return m
            
            
            
t = int(input())
while t > 0:
    t-=1
    n = int(input())
    l = list(map(int,input().split()))
    a = max_water(l)
    b = max_water(l[::-1])
    print(max(a, b))
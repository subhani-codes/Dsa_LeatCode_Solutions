# cook your dish here

def selfdistructive(arr):
    zeros = arr.count('0')
    ones = arr.count('1')
                
    # a= len(stack)
    # b = len(count)
    
    # l = abs(a-b)
    # if l%2 ==0:
    #     print(l//2)
    # else:
    #     print(-1)
    if len(stack)%2 !=0 or zeros == 0 or ones == 0:
        return -1
    
    return abs(zeros - ones)//2



t =int(input())
for i in range(t):
    stack = list(input())
    print(selfdistructive(stack))
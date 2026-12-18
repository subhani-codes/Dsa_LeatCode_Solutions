def parser(arr):
    stack =[]
    count =0
    for i, c in enumerate(arr):

        if c == '<':
            stack.append(c)
            print("i =",i)
        
        if c == '>':
            if not stack :
                break
            stack.pop()
            if not stack:
                count = i+1
    return count 


t = int(input())
for i in range(t):
    stack = list(input())
    print(parser(stack))

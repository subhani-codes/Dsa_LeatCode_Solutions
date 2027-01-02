# def resolveAsteroidCollisions(asteroidList):
#     s = []
#     answ = []
#     for a in asteroidList:
#         if not s and a<0 :
#             answ.append(a)
#         else:
#             if a > 0:
#                 s.append(a)
#             else:
#                 while s:
#                     if  s[-1] < abs(a):
#                         s.pop()
#                         if not s:
#                             break
#                     if  s[-1] == abs(a):
#                         s.pop()
#                         break
#                     if s[-1] > abs(a):
#                         break
def resolveAsteroidCollisions(asteroidList):
    stack = []
    for a in asteroidList:
        alive = True
        while stack and stack[-1] > 0 and a < 0:
            if stack[-1] < -a:
                stack.pop()
            elif stack[-1] == -a:
                stack.pop()
                alive = False
                break
            else:
                alive = False
                break
        if alive:
            stack.append(a)
    return stack
                    
                        
            
        

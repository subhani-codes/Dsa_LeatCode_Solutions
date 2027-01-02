# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()

    left, right = 0, n - 1
    ans = ""
    alice_turn = True

    while left <= right:
        if alice_turn:
            c = s[left]
            left += 1
            ans = min(c + ans, ans + c)
        else:
            c = s[right]
            right -= 1
            ans = max(c + ans, ans + c)
        alice_turn = not alice_turn

    print(ans)
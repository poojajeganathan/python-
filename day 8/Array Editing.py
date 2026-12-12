n = int(input())
li = list(map(int, input().split()))
op = list(input().split())
if op[0] == "D":
    i = int(op[1])
    li.pop(i)
elif op[0] == "U":
    i = int(op[1])
    x = int(op[2])
    li[i] = x
if len(li) == 0:
    print("EMPTY")
else:
    print(*li)

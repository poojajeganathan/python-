n = int(input())
l = list(map(int, input().split()))
pos = []
neg = []
for i in l:
    if i > 0:
        pos.append(i)
    elif i < 0:
        neg.append(i)
print(*pos)
print(*neg)

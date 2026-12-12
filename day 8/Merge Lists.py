n, m = map(int, input().split())
l1 = []
l2 = []
if n > 0:
  l1 = list(map(int, input().split()))
if m > 0:
  l2 = list(map(int, input().split()))
res = []
for i in l1:
    res.append(i)
for i in l2:
    res.append(i)
print(*res)

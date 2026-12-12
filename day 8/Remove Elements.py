size = int(input())
l = list(map(int,input().split()))
ele = int(input())
l2 = []
for i in l:
  if ele != i:
    l2.append(i)
print(*l2)

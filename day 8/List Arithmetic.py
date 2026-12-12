li = list(map(int,input().split()))
s = 0
p = 1
for i in li:
  s += i
  p *= i
print(s)
print(p)

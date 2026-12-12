n = int(input())
l = list(map(int,input().split()))
ma = l[0]
mi = l[0]
for i in range(0,len(l)):
  if l[i] > ma:
    ma = l[i]
  if l[i] < mi:
    mi = l[i]
print(ma,end = " ")
print(mi)

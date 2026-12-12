s = int(input())
li =list(map(int,input().split()))
po = 0
n = 0
z = 0
for i in range(0,len(li)):
  if li[i] > 0:
    po += 1
  elif li[i] < 0:
    n += 1
  else:
    z += 1
print(po,end =" ")
print(n,end=" ")
print(z)

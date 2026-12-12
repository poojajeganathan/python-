size = int(input())
l = list(map(int,input().split()))
#for i in range(size-1,-1,-1):
 #print(l[i],end = " ")
start = 0
end = size-1
while(start<end):
  l[start],l[end]=l[end],l[start]
  start += 1
  end -= 1
print(*l)

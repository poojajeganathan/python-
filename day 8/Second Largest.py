n = int(input())
l = list(map(int,input().split()))
lar = l[0]
sl = None
for i in range(1,len(l)):
  if l[i] > lar:
    sl = lar
    lar = l[i]
  elif l[i]<lar :
    if sl == None or l[i] > sl:
      sl = l[i]
    
if sl == None:
  print("NONE")
else:
  print(sl)

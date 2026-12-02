A,B = map(int,input().split())
print(A + B)
print(A - B)
print(A * B)
if A < 0 or B < 0:
  q=abs(A)//abs(B)
  m=abs(A)%abs(B)
  print(q*-1)
  print(m*-1)
else:
  print(A//B)
  print(A%B)

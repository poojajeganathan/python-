num = int(input())
if num <= 1:
  print("Not Prime Number")
else:
  for x in range (2,(num//2)+1):
    if num%x == 0:
        print(" Not Prime Number")
        break
  else:
    print("Prime Number")

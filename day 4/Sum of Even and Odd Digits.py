n = abs(int(input()))
even = 0
odd = 0
while n > 0:
  dig = n % 10
  if dig % 2 == 0:
    even+=dig
  else:
    odd+=dig
  n = n//10
print(f"Sum of even digits={even}")
print(f"Sum of odd digits={odd}")

  

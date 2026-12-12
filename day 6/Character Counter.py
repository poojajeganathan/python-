s = input()
up = 0
lo = 0
dig = 0
sp = 0
for i in s:
  if i.isupper():
    up += 1
  elif i.islower():
    lo += 1
  elif i.isdigit():
    dig += 1
  else:
    sp += 1
print(up)
print(lo)
print(dig)
print(sp)

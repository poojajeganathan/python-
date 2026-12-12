s = input()
v = 0
c = 0
for i in s:
  if i.lower() in "aeiou":
    v += 1
  elif i.isalpha():
    c += 1
print(v,c)

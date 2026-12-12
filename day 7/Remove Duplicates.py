s = input()
res =""
for ch in s:
  if ch not in res:
    res = res + ch
    
print(res)

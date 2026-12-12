txt = input()
pattern = input()
for i in range(len(txt)):
  if txt[i:i+len(pattern)] == pattern:
    print("YES")
    break
else:
  print("NO")

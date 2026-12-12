s = input()
ind = False
for i in range(0,len(s)-1):
  for j in range(i+1,len(s)):
    if s[i] == s[j]:
      print(s[i])
      ind = True
      break
  if ind:
    break
if ind == False:
  print("No Repeating Character")

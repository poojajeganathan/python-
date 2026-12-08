s = input()
li = list(s)
for i in range(0,len(s)):
    for j in range(0,len(s)-1):
        if li[j]>li[j+1]:
            li[j],li[j+1]=li[j+1],li[j]

print(li)
    

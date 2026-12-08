s = input().lower()
start = 0
end = len(s)-1
ind =True
while start <= end:
    if s[start]!= s[end]:
        ind= False
        break
    start += 1
    end -= 1
if ind:
    print("palindrome")
else:
    print("not a palindrome")

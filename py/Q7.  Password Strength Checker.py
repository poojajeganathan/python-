pw = input()
upper = 0
lower = 0
digit = 0
special = 0
for i in pw:
    if i.isupper():
        upper += 1
    elif i.islower():
        lower += 1
    elif i.isdigit():
        digit += 1
    elif i in "@#$!":
        special += 1
if len(pw) >= 8 and upper >= 1 and lower >= 1 and digit >= 1 and special >= 1:
    print("Strong Password")
else:
    print("Weak Password")

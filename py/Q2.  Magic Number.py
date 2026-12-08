num = int(input())
while num > 9:
    count = 0

    while num > 0:
        dig = num % 10
        count += dig
        num = num // 10

    num = count

if num == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")

    
    
    

tot = 0
count = 0
while True:
    choice = int(input())
    match choice:
        case 1:
            tot += 120
            count += 1
        case 2:
            tot += 250
            count += 1
        case 3:
            tot += 100
            count += 1
        case 4:
            tot += 80
            count += 1
        case 5:
            break
        case _:
            print("invalid")

if tot > 500:
    discount = tot*0.10
else:
    discount = 0

final_bill = tot - discount
print("Total Items:", count)
print("Total Bill:", tot)
print("Discount:", int(discount))
print("Final Bill:", int(final_bill))
    
            

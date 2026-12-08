floors = int(input())
current = int(input())
n = int(input())
total_weight = 0
for i in range(n):
    weight = int(input())
    total_weight += weight
print("Total Weight:", total_weight, "kg")
if total_weight > 500:
    print("Lift Status: Overloaded")
    print("Lift Movement: Not Allowed")

else:
    print("Lift Status: Approved")

    presses = int(input())

    for i in range(presses):
        command = input()

        if command == 'U':
            if current < floors - 1:
                current += 1
            else:
                print("Invalid Movement: Maximum Floor Reached")

        elif command == 'D':
            if current > 0:
                current -= 1
            else:
                print("Invalid Movement: Ground Floor Reached")

    print("Final Floor:", current)

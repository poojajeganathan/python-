n = int(input())
battery = 30
for i in range(n):
    command = input()
    if command == "C":
        battery += 10
        if battery > 100:
            battery == 100
        if battery == 100:
            break
    elif command == "U":
        battery -= 15
        if battery < 0:
            battery = 0
    elif command == "S":
        break
print("Final Battery:", battery, "%")

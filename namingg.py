n = int(input())
mid = n // 2 + 1
for row in range(1, n+1):
    for col in range(1, n+1):
        if col == 1 or row == 1 or row == mid:
            print("*", end=" ")
        elif col == n and row < mid:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

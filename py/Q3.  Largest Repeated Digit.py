n = int(input())
count = [0] * 10
while n > 0:
    dig = n % 10
    count[dig] += 1
    n = n // 10
found = False

for i in range(9,-1,-1):
    if count[i] > 1:
        print(i)
        found = True
        break

if found == False:
    print(-1)

t = int(input())
for i in range(1,t+1):
    op = input()
    if op == "ENCODE":
      s = input()
      for ch in s:
        print(ord(ch),end=" ")
    else:
      aciival = list(map(int,input().split()))
      for a in aciival:
        print(chr(a), end="")
    print()

n = abs(int(input()))
maxval=secmax = -1
if n == 0:
  print("-1")
else:
  while n > 0:
    dig = n % 10
    if dig > maxval:
      secmax=maxval
      maxval=dig
    elif dig < maxval and dig > secmax:
      secmax=dig
      n = n // 10
  print(secmax)

u = int(input())
am = 0
if u > 0 and u<= 100:
  am = u*2
elif u >= 101 and u <= 200:
  am = 200 + (u - 100)*3
elif u >= 201 and u <= 300:
  am = 200 + 300+(u-200)*5
else:
  am = 200+300+500+(u-300)*7

print(f"Electricity Bill: Rs. {am}")

bal = float(input())
wd = int(input())
if wd <= 0:
  print("Invalid withdrawal amount")
elif wd % 100 != 0:
  print(" Withdrawal amount must be a multiple of 100")
elif wd>bal:
  print("Insufficient balance")
elif bal - wd < 1000:
  print("Minimum balance of Rs. 1000 must be maintained")
else:
  print(f"Remaining Balance: {bal-wd:.0f}")

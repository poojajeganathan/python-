s=int(input())
y=int(input())
if y>10:
  bo=s*0.20
  fs=bo+s
  print(f"Bonus: Rs. {int(bo):.1f}")
  print(f"Final Salary: Rs. {int(fs):.1f}")
elif y>=6 and y<=10:
  bo=s*0.15
  fs=bo+s
  print(f"Bonus: Rs. {int(bo):.1f}")
  print(f"Final Salary: Rs. {int(fs):.1f}")
elif y>=3 and y<=5:
  bo=s*0.10
  fs=bo+s
  print(f"Bonus: Rs. {int(bo):.1f}")
  print(f"Final Salary: Rs. {int(fs):.1f}")
else:
  bo=s*0.05
  fs=bo+s
  print(f"Bonus: Rs. {int(bo):.1f}")
  print(f"Final Salary: Rs. {int(fs):.1f}")

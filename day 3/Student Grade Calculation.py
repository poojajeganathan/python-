m1 = int(input())
m2 = int(input())
m3 = int(input())
m4 = int(input())
m5 = int(input())
tot = m1+m2+m3+m4+m5
print("Total Marks:",tot)
avg = tot/5
print(f"Average Marks: {avg:.2f}")
if avg >=90:
    print("Grade: A")
elif (avg >= 80 and avg <= 89):
    print("Grade: B")
elif (avg >= 70 and avg <= 79):
    print("Grade: C")
elif (avg >= 60 and avg <= 69):
    print("Grade: D")
elif (avg >= 50 and avg <= 59):
    print("Grade: E")
else:
    print("Grade: Fail")

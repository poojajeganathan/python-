pur_am = int(input())
if pur_am > 10000:
    dis = pur_am * 0.2
    final = pur_am - dis
    print(f"Discount Amount: {dis:.2f}")
    print(f"Final Bill: {final:.2f}")
elif pur_am >= 5000 and pur_am <= 10000:
    dis = pur_am * 0.1
    final = pur_am - dis
    print(f"Discount Amount: {dis:.2f}")
    print(f"Final Bill: {final:.2f}")
elif pur_am >= 2000 and pur_am <= 4999:
    dis = pur_am * 0.05
    final = pur_am - dis
    print(f"Discount Amount: {dis:.2f}")
    print(f"Final Bill: {final:.2f}")
else:
    dis = 0
    final = pur_am
    print(f"Discount Amount: {dis:.2f}")
    print(f"Final Bill: {final:.2f}")

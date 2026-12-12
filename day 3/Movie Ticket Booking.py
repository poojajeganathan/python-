age = int(input())
price = int(input())
if age < 12:
    dis = price * 0.5
    final = price - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
elif age <=25:
    dis = price * 0.2
    final = price - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
elif age <= 59:
    dis = 0
    final = price - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
else:
    dis = price * 0.3
    final = price - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
    

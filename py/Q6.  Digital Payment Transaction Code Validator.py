pin = input()
if len(pin) == 6:
    digit_sum = 0
    even_count = 0

    for i in pin:
        digit = int(i)
        digit_sum += digit

        if digit % 2 == 0:
            even_count += 1

    if digit_sum % 3 == 0 and pin[0] != pin[-1] and even_count >= 2:
        print("Valid Transaction ID")
    else:
        print("Invalid Transaction ID")
else:
    print("Invalid Transaction ID")


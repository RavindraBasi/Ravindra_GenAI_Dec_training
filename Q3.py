order_amount = float(input("Enter order amount: "))
membership = input("Are you a member (yes/no): ").strip().lower()

if not (0 <= order_amount <= 100000):
    print("Invalid order amount.")

elif membership != "yes" and membership != "no":
    print("Invalid membership status.")

else:
    if order_amount >= 5000:
        discount_percentage = 15

    elif order_amount >= 2000 and membership == "yes":
        discount_percentage = 10

    else:
        discount_percentage = 0

    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount

    print("Original Amount:", order_amount)
    print("Discount Percentage:", discount_percentage, "%")
    print("Discount Amount:", discount_amount)
    print("Final Payable Amount:", final_amount)

    if discount_percentage > 0:
        print("Status: Eligible for discount.")
    else:
        print("Status: Not eligible for discount.")
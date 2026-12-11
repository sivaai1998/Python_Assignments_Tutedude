# User Menu(while loop + break/continue)

# Task 3: User Menu (while loop + break/continue)

orders = []

while True:
    print("1 - Add order amount")
    print("2 - Show all orders and totals")
    print("q - Quit")

    choice = input("Enter your choice: ").lower()
    #1. Add order amount
    if choice == "1":
        try:
            order_amount = int(input("Enter order amount: "))
            if order_amount < 0:
                print("Error: Amount cannot be negative")
                continue
            orders.append(order_amount)
            print("Order added successfully!")
        except ValueError:
            print("Error: Please enter a valid integer")
            continue
    #2. Show all orders
    elif choice == "2":
        if len(orders) == 0:
            print("No orders available")
            continue
        print("\n----- ALL ORDERS -----")
        total = 0
        for i in range(len(orders)):
            amount = orders[i]
            if amount >= 2000:
                discount = 15
            elif 1500<= amount < 2000:
                discount = 10
            elif 1000<= amount < 1500:
                discount = 7
            else:
                discount = 0
            final_amount = amount - (amount * discount / 100) 
            final_amount = final_amount - (5/100)*final_amount
            print("Order:", i + 1)
            print("Original amount:", amount)
            print("Discount:", discount, "%")
            print("Final amount:", final_amount)

            total = total + final_amount

        print("----------------------")
        print("Total orders:", len(orders))
        print("Grand total:", total)

    #2. Option q: Quit
    elif choice == "q":
        print("Exiting the program...")
        break

    # Invalid menu choice
    else:
        print("Invalid choice! Please select 1, 2 or q.")
        continue

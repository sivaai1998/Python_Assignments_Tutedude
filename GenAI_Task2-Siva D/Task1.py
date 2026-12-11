# Discount Rules (if/elif/else)

try:
        #1.reads a integer from user input
        order_amount = int(input("Enter an integer amount value: "))
        #2. apply discount rules and print the final amount 
        if order_amount >=2000:
            print("15percent discount amount :",(order_amount-(order_amount*(15/100))))
            sb = (order_amount-(order_amount*(15/100)))
        elif 1500<=order_amount<2000:
            print("10percent discount amount :",(order_amount-(order_amount*(10/100))))
            sb = (order_amount-(order_amount*(10/100)))
        elif 1000<=order_amount<1500:
            print("7percent discount amount :",(order_amount-(order_amount*(7/100))))
            sb = (order_amount-(order_amount*(7/100)))
        else:
            print("0percent discount amount :",order_amount)
            sb = order_amount
        # 4. Extra (optional):
        subtotal = sb
        tax = subtotal*(5/100) # 5 percentage tax after discount
        final_total = subtotal-tax
        print("subtotal :",subtotal)
        print("tax :",tax)
        print("final total :",final_total)

except ValueError:
    print("Error: Please enter a valid integer number")

finally:
    #3. Exiting the program
    print("Exiting the program")

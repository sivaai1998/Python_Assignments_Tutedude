# Process multiple orders (for loop)
#1. Order list
orders = [1200,2500,800,1750,3000]
print("order_amount -> discount% -> final_amount")
final_amount_list =[] 
no_orders = 0
for i in orders:
        order_amount = i
        try:
                #1.reads a integer from user input
                order_amount = int(order_amount)
                #2. apply discount rules and print the final amount 
                if order_amount >=2000:
                   # print("15percent discount amount :",(order_amount-(order_amount*(15/100))))
                    pv = "15%"
                    sb = (order_amount-(order_amount*(15/100)))
                elif 1500<=order_amount<2000:
                    #print("10percent discount amount :",(order_amount-(order_amount*(10/100))))
                    pv = "10%"
                    sb = (order_amount-(order_amount*(10/100)))
                elif 1000<=order_amount<1500:
                    #print("7percent discount amount :",(order_amount-(order_amount*(7/100))))
                    pv = "7%"
                    sb = (order_amount-(order_amount*(7/100)))
                else:
                    #print("0percent discount amount :",order_amount)
                    pv = "0%"
                    sb = order_amount
                # 4. Extra (optional):
                subtotal = sb
                tax = subtotal*(5/100) # 5 percentage tax after discount
                final_total = subtotal-tax
                #print("subtotal :",subtotal)
                #print("tax :",tax)
                #print("final total :",final_total)
                print(f"{order_amount}      ->     {pv}      ->      {final_total}")
                final_amount_list.append(final_total)
                if pv !="0%":
                     no_orders += 1 
        except ValueError:
            po=1

#2. Extra(optional)
total_revenue = sum(final_amount_list)
print("total revenue after discounts: ",total_revenue)

print("number of orders that received a discount(discount>0):",no_orders)
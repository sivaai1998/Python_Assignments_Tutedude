# Mini Problem: Export discounted prices
# Create a dictionary
prices = {"Mouse":500,"Keyboard":800,"Monitor":7000,"Pendrive":400,"Camera":5000}

# ask user to discount percentage
discount = float(input("Enter discount percentage without '%' symbol: "))

# write a dicount prices
count = 0
sum_dicounted_price = 0
with open("discount_report.txt","w") as file:
    file.write("Product | Original Price | Discounted Price\n")
    for key,value in prices.items():
        discount_price = value-(value*(discount/100))
        file.write(f"{key} | {value} | {discount_price}\n")
        count = count+1
        sum_dicounted_price = sum_dicounted_price+discount_price

# read and print
with open("discount_report.txt","r") as file:
    print(file.read())

# Extra(Optional): write a summary at the bottom of file
X = count
Y = sum_dicounted_price/count

with open("discount_report.txt","w") as file:
    file.write("-------------summary---------------\n")
    file.write(f"Total Items : {X}\n")
    file.write(f"Average Discounted Price : {Y}\n")

with open("discount_report.txt","r") as file:
    print(file.read())
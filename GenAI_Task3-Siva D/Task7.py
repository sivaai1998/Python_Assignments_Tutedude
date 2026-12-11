# Mini Problem: Menu Using Functions
# 1.
def add_price(prices_list,price):
    lt = []
    for i in prices_list:
        lt.append(i+price)
    return lt

# 2.
def get_average_price(price_list):
    return sum(price_list)/len(price_list)

# 3.
def get_max_price(price_list):
    i_e = price_list[0]
    for i in price_list[1:]:
        if i_e > i:
            max_price = i_e
            i_e = i_e
        else:
            i_e = i
            max_price = i_e
    return max_price

print(get_max_price([300,800,100]))
print(get_average_price([300,800,100]))
print(add_price([300,800,100],100))

while True:
    price_list = [100,200,300]
    price = 100
    choice = input("Enter a choice :")
    if choice == "1":
        print(add_price(price_list,price))
    elif choice == "2":
        print(get_average_price(price_list))
    elif choice == "3":
        print(get_max_price(price_list))
    elif choice == "q":
        exit()
    else:
        print("please enter a right choice: 1 or 2 or 3 or q")

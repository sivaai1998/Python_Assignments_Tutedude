# Create a product info file(User Input)
user_product_list = []

for i in range(3):
    while True:
        a = input("Enter a Product name with price ,seperated :")
        try:
            v1,v2 = a.split(",")
            user_product_list.append(f"{v1}|{int(v2)}")
            break
        except:
            print("invalid input")
            continue
        
print(user_product_list)

with open("products.txt","w") as file:
    # 3. ProductName|Price
    file.write("ProductName|Price\n")
    for i in user_product_list:
        file.write(f"{i}\n")

# Read the file and print
with open("products.txt","r") as file:
    print(file.read())

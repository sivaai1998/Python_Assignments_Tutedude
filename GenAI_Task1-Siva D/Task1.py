#Product Collection(Lists&Tuples)
#1. Create a list variable
products = ["mobiles","washing_machine","refrigirators","laptops","desktops","keyboards"]

#2. Create a tuple
sample_product = ("Asus_Expertbook_P3",70000,"Electronics")

#3. print the 2nd and last product from product list
print(products[1],products[-1])

#4.Append two new product names
products.append("mouse")
products.append("earbuds")
print(products)
# Inside of taking two append we can use directly extend also eg: products.extend(["mouse","earbuds"])

# Extra(optional) : 
sample_product_list = list(sample_product)
sample_product_list[1]=80000
sample_product = tuple(sample_product_list)





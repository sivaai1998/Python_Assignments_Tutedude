# Combined Operators
products = ["pixel_10a","samsung_ultra_s26","moto_edge_60","poco_x7","vivo_s2","iqoo_11"]
price_dict = {"pixel_10a":54000.0,"samsung_ultra_s26":85000.0,"moto_edge_60":29999.0,"poco_x7":35500.0,"vivo_s2":43000.0,"iqoo_11":50000.0}
categories = ["Mobiles","Mobiles","Mobiles","Mobiles","Mobiles","Mobiles"]
#1. create a list of tuples
catalog = []
for i in range(len(products)):
    t = (products[i],price_dict[products[i]],categories[i])
    catalog.append(t)

#2. create a new dictionary
category_to_products = {}

for product,price,category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product)
print(category_to_products)

#3. max category
max_category = max(category_to_products,key=lambda x: len(category_to_products[x]))
print("category with maximum products :",max_category) 
print("products :",category_to_products[max_category])
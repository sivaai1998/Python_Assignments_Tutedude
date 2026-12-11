# Product Pricing(Dictionaries)

#1. Create a dictionary
price_dict = {"pixel_10a":54000.0,"samsung_ultra_s26":85000.0,"moto_edge_60":29999.0,"poco_x7":35500.0,"vivo_s2":43000.0,"iqoo_11":50000.0}
print(price_dict)

#2. add a new product with price to price_dict
price_dict["nokia220"] = 2500.0
print(price_dict)
# update a price of existing product
price_dict['iqoo_11'] = 48000.0
print(price_dict)
# remove the product by name with handling
try:
    del price_dict["poco_x7"]
except:
    po = 1

#3. print average of price of all products
print("Average price of all products : ",sum(list(price_dict.values()))/int(len(price_dict)))

#Extra (Optional): print the product with both the maximum and minimum prices


for key,val in price_dict.items():
    if val == min(list(price_dict.values())):
        print("minimum price product:",key,val)
    elif val == max(list(price_dict.values())):
        print("maximum price product:",key,val)

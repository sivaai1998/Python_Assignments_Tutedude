# Categories(Sets)
#1. Create a set of categories
categories = ["Electronics","Mobiles","Fashion","Home","Toys"]
categories_set = set(categories) 

#2. add new category
categories_set.add("Food")
print("After adding new category:",categories_set)

# add dupliacte category
categories_set.add("Fashion")
print("after adding duplicate category :",categories_set)

#3. print the category of boolan value
print("Home" in categories_set)

#4.Extra (Optional) :
print("Total no of unique categories :",len(categories_set))
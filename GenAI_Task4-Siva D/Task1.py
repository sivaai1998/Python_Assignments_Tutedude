# Write a Sale Records to a File

# 1&2. create a list of sales amount
sales_list = [1200,450,980,1500,3000]

# 3. Open a file in w mode
with open("sales_data.txt","w") as file:
    # 4. each sale on new line in a file
    for i in sales_list:
        file.write(f"{i}\n")

# 5. close the file ,reopen to print contents
file.close()

with open("sales_data.txt","r")  as file:
    contents = file.read()
    print(contents)

# Extra (optional):
sales_list = [1200,450,980,1500,3000]

# Open a file in w mode
with open("sales_data.txt","w") as file:
    # each sale on new line in a file
    for i in sales_list:
        file.write(f"{i},")

# close the file ,reopen to print contents
file.close()
with open("sales_data.txt","r")  as file:
    contents = file.read()
    print(contents)
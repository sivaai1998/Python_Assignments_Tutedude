# Append a new sales

# 1. Append these new sales to the same file
with open("sales_data.txt","a") as file:
    file.write(f"{5000}\n")
    file.write(f"{2500}\n")
    file.write(f"{1700}\n")

# 2. after appending reopen the and print the entire updated file.
with open("sales_data.txt","r") as file:
    u_file = file.read()
    print(u_file)

# Extra(Optional) :

with open("sales_data.txt","r") as file:
    print(len(file.readlines()))
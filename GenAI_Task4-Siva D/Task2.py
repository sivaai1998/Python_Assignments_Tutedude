# Read file in different ways

# 1. read the entire file using .read()
with open("sales_data.txt","r") as file:
    f_read = file.read()
    print(f_read)

# 2. Read the first line using .readline()
with open("sales_data.txt","r") as file:
    f_read = file.readline()
    print(f_read)

# 3. Read all lines using a .readlines() convert into a list of integers.
list_integers = []
with open("sales_data.txt","r") as file:
    for i in file.readlines():
        list_integers.append(int(i.strip()))
    print(list_integers)
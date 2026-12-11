# Generate Summary Report from file

# 1. Read all sales Values 
l_integers = []
with open("sales_data.txt","r") as file:
    r_all= file.readlines()
    # 2. Convert them into integers
    for i in r_all:
        l_integers.append(int(i.strip()))

# 3. calculate and print
if len(l_integers) > 0:
    print("Total_Sales : ",len(l_integers))
    print("Highest_Sales : ",max(l_integers))
    print("Lowest_Sales : ",min(l_integers))
    print("Average_Sales : ",(sum(l_integers)/len(l_integers)))
else:
    print("No sales available in a file")
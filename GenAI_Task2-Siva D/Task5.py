# Loop Control with Conditions(break & continue)

#1. list of daily sales
daily = [200,150,0,400,50,-1,300]
total_sales = 0
for i in daily:
    if i == -1:
        print("Corrupted")
        break
        exit()
    elif i == 0:
        print("no sales")
        continue
    elif i > 0:
        total_sales +=i
        print(total_sales)

#2. print final total
print(total_sales)


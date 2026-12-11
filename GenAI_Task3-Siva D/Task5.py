# Using filter() : Filter Expensive Products
prices = [100,250,400,1200,50,2000,850]

# 1.
result1 = filter(lambda x : x>500,prices)
print(list(result1))

# 2. 
result2 = filter(lambda x:x<=500,prices)
print(list(result2))
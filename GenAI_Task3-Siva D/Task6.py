# Combined Utility Function:

def process_prices(prices):
    # 2. use map + lambda
    mr = map(lambda x : x-x*(10/100),prices)
    dicount_prices = list(mr)

    # 3. use filter

    fr = filter(lambda x:x>300,dicount_prices)

    # 4. print()
    print("discounted_prices",dicount_prices)
    print("filtered_prices",list(fr))

# 1. Take a list of prices
prices = [100,250,400,1200,50,2000,850]
process_prices(prices)
process_prices([100,500,900,50,750])


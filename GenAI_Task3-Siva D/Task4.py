# Using map()
prices = [100,250,400,1200,50]

gst = lambda price:price+(0.18*price)

prices_with_gst = map(gst,prices)


print(f"original prices : {prices}")
print(f"prices after GST : {list(prices_with_gst)}")

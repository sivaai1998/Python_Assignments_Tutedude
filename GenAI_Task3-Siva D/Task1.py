# Basic function :Price after discount

def apply_discount(price,discount_percent=5 ):#2. default discount
    # Extra (optional) : add a condition 
    if discount_percent <= 60:
        price_after_discount = price - (discount_percent/100)*price
    else:
        print("discounts never exceed 60%")
    #1. returns a price after discount    
    return price_after_discount

#3. Test the funtion
#4. 
print(apply_discount(1000,10))

#5.
print(apply_discount(1000))




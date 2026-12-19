running_total=0

def calculate_discount(price,discount):
    final_price= price - (price * discount /100)
    return final_price

def calculate_discount_impure(price,discount):
    global running_total

    final_price=price-(price * discount /100)
    running_total+= final_price
    return final_price

print("PURE FUNCTION")
print("Final Price:", calculate_discount(1000,10))
print("Final price:", calculate_discount(2000,20))
print("Final price:", calculate_discount(1500,5))

print("\nIMPURE FUNCTION")
print("Final price:", calculate_discount_impure(1000,10))
print("Final price:", calculate_discount_impure(2000,20))
print("Final price:", calculate_discount_impure(1500,5))

print("Running total:", running_total)

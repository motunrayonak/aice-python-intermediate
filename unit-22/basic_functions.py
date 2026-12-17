def greet_user(name):
    """Greet user by name."""
    print(f"Hello, {name}! welcome to python")

def calculate_total (price,quantity):
     """calculate the total cost of items"""
     total=price*quantity
     print(f"Total cost: #{total:,.2f}")

     greet_user ("Ronke")
     greet_user ("motunrayo")

     calculate_total (2000,3)
     calculate_total(1500,5)



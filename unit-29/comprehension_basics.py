numbers=[2,4,6,8,10,12,14,16]
squared_numbers=[num ** 2 for num in numbers]
filtered_numbers=[num for num in numbers if num >8 ]
print("squared number:",squared_numbers)
print("numbers greater than 8:", filtered_numbers)


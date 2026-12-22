import math
import random

print("===MATH OPERATIONs===")

number=25.6

print("square root of 144.", math.sqrt(144))
print("Rounding up 25.6.", math.ceil(number))
print("Value of pi:",math.pi)

print("\n === RANDOM OPERATIONS ===")

print("Random number:",random.randint(1,100))

names=["Ada","John","Mary","Peter"]
print("Random name:",random.choice(names))

numbers=[1,2,3,4,5]
random.shuffle(numbers)
print("Shuffled Numbers:",numbers)


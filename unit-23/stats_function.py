def analyse(numbers):
    minimum=min(numbers)
    maximum=max(numbers)
    average=sum (numbers)/len(numbers)

    return minimum,maximum,average

scores=[45,70,85,90,60]
smallest,largest,average=analyse(scores)

print("Minimum:",smallest)
print("Maximum:", largest)
print("Average:", average)

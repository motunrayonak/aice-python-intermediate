scores=[85,45,70,30,60,90,55,40]
results=["pass" if score >= 50 else "fail" for score in scores]
print(scores)
print(results)

nested_list=[
        [1,2,3],
        [4,5,6],
        [7,8,9]
        ]

flattened_list=[item for sublist in nested_list for item in sublist]

print(nested_list)
print(flattened_list)

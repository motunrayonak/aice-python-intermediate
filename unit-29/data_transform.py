raw_names=[
        "JOHN DOE",
        "Mary Smith",
        "peter james",
        "sARAH jAMES",
        "david brown"
        ]
cleaned_names=[name.strip().title() for name in raw_names]

kilometres=[1,5,10,15,20]
miles=[round(km * 0.621371,2) for km in kilometres]
print(cleaned_names)
print(kilometres)
print(miles)

def convert_number():
    try:
        value=input("Enter a number:")
        number=int(value)

    except ValueError:
        print("Error: please enter a valid number.")

    else:
        print("Conversion successful!")
        print("your number is:",number)

    finally:
        print("Number conversion process completed.")



        def check_age(age):
            if age <0:
                raise ValueError("Age cannot be negative.")
            return f"your age is {age}."

        print("NUMBER CONVERSION")
        convert_number()

        print("\nAGE VALIDATION")

        try:
            print(check_age(-5))
        except ValueError as error:
            print("Error:",error)

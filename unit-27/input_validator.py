def get_valid_age():
    while True:
        try:
            age=int(input("Enter your age(1-120):"))

            if age <1 or age >120:
                print("Invalid age. please enter an age between 1 and 120.")

            else:
                print(f"Valid age:{age}")
                return age

            except ValueError:
                print("Invalid input. please enter numbers only.")

                get_valid_age()

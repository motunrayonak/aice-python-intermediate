def safe_divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."

    def safe_convert(value):
        try:
            return int (value)
        except ValueError:
            return "Error: Invalid number."

        def safe_list_access(items,index):
            try:
                return items[index]
            except IndexError:
                return "Error:List index is out of range."

            print("Safe Divide:")
            print(safe_divide(10,2))
            print(safe_divide(10,0))

            print("\nSafe Convert:")
            print(safe_convert("25"))
            print(safe_convert("hello"))

            print("\nSafe List Access:")
            fruits=["Apple","Mango","Orange"]
            print(safe_list_access(fruits,1))
            print(safe_list_access(fruits,5))



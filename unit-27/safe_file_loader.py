def load_file(filename):
    try:
        with open(filename,"r")as file:
            content=file.read()

    except FileNotFoundError:
        print(f"Error: The file '{filename}'was not found.")

    else:
        print("File read successful!")
        print("File content:")
        print(content)


        load_file("existing_file.txt")
        load_file("missing_file.txt")

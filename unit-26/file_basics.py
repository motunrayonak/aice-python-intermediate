with open("my_notes.txt","w") as file:
    file.write("Welcome to python file handling.\n")
    file.write("I am learning how to work with files.\n")
    file.write("The with statement makes file handling easier.\n")
    file.write("The readiness () method reads all lines. \n")
    file.write("python is an interesting programming language.\n")

    with open ("my_notes.txt","r") as file:
        lines = file.readlines()

        for number,line in enumerate(lines,start=1):
            print(f"{number}.{line.strip()}")

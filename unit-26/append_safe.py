import os

with open ("records.txt","w") as file:
    file.write("John - 75\n")
    file.write("Mary - 85\n")
    file.write("David - 90\n")

    with open ("records.txt","a")as file:
        file.write("Grace - 80\n")
        file.write("Peter - 95\n")

        if os.path.exists("records.txt"):
            with open ("records.txt","r")as file:
                records=file.readlines()

                print("Student Records:")
                for number, record in enumerate(records, start=1):
                    print(f"{number}.{record.strip()}")
                else:
                    print("The file does not exist.")


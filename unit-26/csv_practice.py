import csv

records=[
        {"Name":"John", "Age":22, "Course":"Python"},
        {"Name":"Mary","Age":24,"Course":"Data"},
        {"Name":"David","Age":21,"Course":"Web Development"},
        {"Name":"Grace","Age":23,"Course":"Cybersecurity"}
        ]

with open ("students.csv","w",newline="") as file:
    fieldnames=["Name","Age","Course"]
    writer=csv.DictWriter(file,fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(records)

    print("Records Saved Successfully!")

    with open("students.csv","r")as file:
        reader=csv.DictReader(file)

        print("\nStudent Records:")
        for row in reader:
            print(f"Name:{row['name']},Age:{row['age']},Course:{row['course']}")




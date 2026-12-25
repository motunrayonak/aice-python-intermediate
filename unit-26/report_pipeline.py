with open("students.txt","r")as file:
    lines=file.readlines()

    cleaned_names=[]

    for line in lines:
        name=line.strip()
        if name:
            cleaned_names.append(name.title())

            report=["STUDENT REPORT","==========="]

            for number, name in enumerate (cleaned_names,start=1):
                report.append(f"{number}.{name}")

                report.append(f"\nTotal studentsi: {len(cleaned_names)}")
                with open ("student_report.txt","w") as file:
                    file.write("\n".join(report))

                    print("Report generated successfully!")

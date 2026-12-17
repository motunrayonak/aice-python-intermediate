def get_grade (score):
    if score >=70:
        return "A"
    elif score >=60:
        return "B"
    elif score >=50:
        return "C"
    elif score >=45:
        return"D"
    else:
        return "F"

def get_remark(grade):
    if grade =="A":
        return "Excellent"
    elif grade =="B":
        return "Very Good"
    elif grade == "C":
        return "Good"
    elif grade== "D":
        return "Pass"
    else:
        return "Fail"
    def print_result(student):
        grade=get_grade(student['score'])
        remark=get_remark(grade)

print (f"Student:{student['name']}")
print(f"Score:{student['score']}")
print(f"Grade:{grade}")
print(f"Remark: {remark}")
print("-" * 30)

students=[
        {"name": "Ada","score":85},
        {"name":"John","score":67},
        {"name":"Mary","score":54},
        {"name":"David","score":42}
        ]
       


    

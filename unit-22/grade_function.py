def get_grade(score):
    """Return a letter grade based on the score"""
    if score <0 or score >100:
        return "invalid score"

    if score >=70:
        return "A"

    if score >=60:
        return "B"

    if score >=50:
        return "C"

    if score >=45:
        return"D"
    
    return"F"

print("score: 85, Grade:", get_grade(85))
print("score:65, Grade:", get_grade(65))
print("score:40,Grade:", get_grade(40))
print("score:55,Grade:",get_grade(55))

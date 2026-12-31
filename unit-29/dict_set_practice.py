names=["ada","John","Mary","Peter","Jane","David"]
scores=[85,72,90,68,95,80]

student_scores={
        name: score
        for name, score in zip (names,scores)
        }

print(student_scores)

name_list=["Ada","Anna","John","James","Mary","Michael"]
unique_letters={name[0] for name in name_list }

print(unique_letters)

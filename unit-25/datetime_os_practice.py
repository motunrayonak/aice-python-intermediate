import datetime
import os

print("====DATE AND TIME====")

now=datetime.datetime.now()

formatted_date=now.strftime("%d/%m/%y")
formatted_time=now.strftime("%|:%m:%s %p")
print("Current Date:",formatted_date)
print("Current Time:",formatted_time)

deadline=now +datetime.timedelta(days=30)
print("Deadline(30 days from today):", deadline.strftime("%d/%m/%y"))

print("\n === DIRECTORY OPERATIONS ===")

directory="practice_folder"
if os.path.exists(directory):
    print("Directory already exists:",directory)
else:
    os.makedirs(directory)
    print("Directory created successfully:",directory)



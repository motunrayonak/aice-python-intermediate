import my_utils
print("Application:", my_utils.APP_NAME)
greeting =my_utils.greet_user("Raodat")

print("\nGreeting:",greeting)
total=my_utils.calculate_total(500,4)
print("Total cost:#",total)

patient=my_utils.format_patient_record("John Doe",30,"Medical Records")
print("\npatient information:")
print(patient)

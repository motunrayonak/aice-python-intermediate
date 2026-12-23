import my_utils
import datetime

def generate_report():
    report_date=datetime.datetime.now().strftime("%d/%m/%y")
    print("-"*40)
    print(my_utils.APP_NAME)
    print("DAILY REPORT")
    print("-"*40)

    print("Report Date:",report_date)
    print(my_utils.greet_user("Raodat"))

    total=my_utils.calculate_total(500,4)
    print(f"Total cost: # {total:,}")
    
    patient=my_utils.format_patient_record("John Doe",30,"Medical Records")
    print("In Patient Information")
    print(patient)
    print("-" *40)
    print("End Of Report")
    if __name__=="__main__":
        generate_report()

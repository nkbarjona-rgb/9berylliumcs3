class Patient:
    def __init__(self, name: str, bill: float):
        self.name = name  # stores patient's name
        self.bill_amount = bill  # stores original bill

    def get_name(self):
        return self.name  # returns patient's name

    def set_name(self, name: str):
        self.name = name  # updates patient's name

    def get_bill_amount(self):
        return self.bill_amount  # returns the original bill

    def set_bill_amount(self, bill: float):
        if bill < 0:  # checks if bill is negative
            return "Invalid bill amount. Has to be a positive integer"  # shows an error message kapag invalid
        else:
            self.bill_amount = bill  # updates the bill amount

    def calculate_bill(self):
        return self.bill_amount  # returns the bill without discounts

    def display_patient_type(self):
        print("Patient Type: Regular Patient")  # displays the patient type

class SeniorCitizenPatient(Patient):
    def __init__(self, name: str, bill: float):
        super().__init__(name, bill)  # inherits the parent's attributes

    def calculate_bill(self):
        discount = 0.20  # starts the 20% discount
        return self.bill_amount * (1 - discount)  # calculates the discounted bill

    def display_patient_type(self):
        print("Patient Type: Senior Citizen")  # displays the patient type

class PhilHealthPatient(Patient):
    def __init__(self, name: str, bill: float):
        super().__init__(name, bill)  # inherits the parent's attributes

    def calculate_bill(self):
        discount = 0.15  # starts the 15% discount
        return self.bill_amount * (1 - discount)  # calculates the discounted bill

    def display_patient_type(self):
        print("Patient Type: PhilHealth Member")  # displays the patient type

# Creates 3 patient objects
patient1 = Patient("Juan Dela Cruz", 15000.00)
patient2 = SeniorCitizenPatient("Maria Santos", 15000.00)
patient3 = PhilHealthPatient("Pedro Reyes", 15000.00)

print("Hospital Billing System")  # Shows the system title
print("-----------------------")  # separator

# Displays the regular patient's information
print(f'Patient Name: {patient1.get_name()}')
patient1.display_patient_type()
print(f'Original Bill: ₱{patient1.get_bill_amount():,.2f}')
print(f'Final Bill: ₱{patient1.calculate_bill():,.2f}')
print(" ")

# Displays the senior citizen's information
print(f'Patient Name: {patient2.get_name()}')
patient2.display_patient_type()
print(f'Original Bill: ₱{patient2.get_bill_amount():,.2f}')
print(f'Final Bill: ₱{patient2.calculate_bill():,.2f}')
print(" ")

# Displays the PhilHealth member's information
print(f'Patient Name: {patient3.get_name()}')
patient3.display_patient_type()
print(f'Original Bill: ₱{patient3.get_bill_amount():,.2f}')
print(f'Final Bill: ₱{patient3.calculate_bill():,.2f}')


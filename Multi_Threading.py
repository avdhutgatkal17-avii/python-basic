# Q2. Hospital Patient Management System (Moderate – 7 Marks)
# Create a Python program to manage patient registration and consultation using
# multithreading.
# 1. Create a class named Patient with:
# o Patient ID
# o Patient Name
# o Disease Name
# 2. Create two threads:
# o Registration Thread
# o Consultation Thread
# 3. The Registration Thread should display patient details.
# 4. The Consultation Thread should display consultation status.
# 5. Handle the following exceptions:
# o Patient ID should be numeric.
# o Patient Name should not be empty.
# o Disease Name should not be empty
import threading
# Creating Patient class
class Patient:
    def __init__(self, patient_id, name, disease):
        # Validate patient ID
        if not patient_id.isdigit():
            raise ValueError("Patient ID must be numeric!")
        # Validate patient name
        if name.strip() == "":
            raise ValueError("Patient name cannot be empty!")
        # Validate disease name
        if disease.strip() == "":
            raise ValueError("Disease name cannot be empty!")
        self.patient_id = patient_id
        self.name = name
        self.disease = disease
# Registration Thread function
def registration(patient):
    print("\n--- Patient Registration ---")
    print("Patient ID:", patient.patient_id)
    print("Patient Name:", patient.name)
    print("Disease:", patient.disease)
# Consultation Thread function
def consultation(patient):
    print("\n--- Patient Consultation ---")
    print("Patient:", patient.name)
    print("Consultation Status: In Progress")
    print("Consultation Completed!")
try:
    # Accept patient details
    pid = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    disease = input("Enter Disease Name: ")
    # Create patient object
    p = Patient(pid, name, disease)
    # Create two threads
    t1 = threading.Thread(target=registration, args=(p,))
    t2 = threading.Thread(target=consultation, args=(p,))
    # Start both threads
    t1.start()
    t2.start()
    # Wait for both threads
    t1.join()
    t2.join()
except ValueError as e:
    print("Error:", e)
except Exception as e :
    print("Something went wrong:", e)

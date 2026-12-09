
import threading

# Creating Student class
class Student:
    def __init__(self, student_id, name, subject):
        # Validate student ID
        if not student_id.isdigit():
            raise ValueError("Student ID must be numeric!")

        # Validate student name
        if name.strip() == "":
            raise ValueError("Student name cannot be empty!")

        # Validate subject name
        if subject.strip() == "":
            raise ValueError("Subject name cannot be empty!")

        self.student_id = student_id
        self.name = name
        self.subject = subject


# Registration Thread function
def registration(student):
    print("\n--- Student Registration ---")
    print("Student ID:", student.student_id)
    print("Student Name:", student.name)
    print("Subject:", student.subject)


# Examination Thread function
def examination(student):
    print("\n--- Student Examination ---")
    print("Student:", student.name)
    print("Examination Status: In Progress")
    print("Examination Completed!")


try:
    # Accept student details
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    subject = input("Enter Subject Name: ")

    # Create student object
    s = Student(sid, name, subject)

    # Create two threads
    t1 = threading.Thread(target=registration, args=(s,))
    t2 = threading.Thread(target=examination, args=(s,))

    # Start both threads
    t1.start()
    t2.start()

    # Wait for both threads
    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Something went wrong:", e)

# Q1. Movie Ticket Booking System (Easy – 5 Marks)
# Create a Python program for a movie ticket booking system.
# 1. Accept the following details from the user:
# o Customer Name
# o Number of Tickets
# o Ticket Price
# 2. Calculate and display the total ticket cost.
# 3. Handle the following errors using exception handling:
# o Customer name should not be empty.
# o Number of tickets should be greater than 0.
# o Ticket price should be greater than 0.
# o Invalid input type.
try:
    # Accept customer details
    name = input("Enter customer name: ")
    if name.strip() == "":
        raise ValueError("Customer name cannot be empty!")
    if not name.replace(" ", "").isalpha():
        raise TypeError("Customer name should be in a alphabhates") 
    
    tickets = int(input("Enter number of tickets: "))
    if tickets <= 0:
        raise ValueError("Number of tickets must be greater than 0!")
    price = float(input("Enter ticket price: "))
    if price <= 0:
        raise ValueError("Ticket price must be greater than 0!")
    # Calculate total cost
    total = tickets * price
    # Display booking details
    print("\n----- Movie Ticket Booking -----")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Cost:", total)
except ValueError as e:
    print("Error:", e)
except Exception as e:
    print("Something went wrong:", e)

# Q3. Online Shopping Order Management System (Difficult – 8 Marks)
# Create a Python program for an online shopping order system.
# 1. Create a class named Order with:
# o Order ID
# o Product Name
# o Quantity
# o Available Stock
# 2. Create the following methods:
# o place_order()
# o update_stock()
# o display_order()
# 3. Handle the following exceptions:
# o Invalid Order ID
# o Quantity less than or equal to zero
# o Ordered quantity greater than available stock
# 4. Create two threads:
# o Order Processing Thread
# o Stock Update Thread
# 5. Display the updated stock after order processing.
# Creating Order class
import threading
class Order:
  def __init__(self, order_id, product, quantity, stock):
# Validate Order ID
    if not order_id.isdigit():
      raise ValueError("Invalid Order ID!")
    self.order_id = order_id
    self.product = product
    self.quantity = quantity
    self.stock = stock
    self.order_placed = False
    # Used to coordinate two threads
    self.event = threading.Event()
# Method to place order
  def place_order(self):
    try:
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero!")
        if self.quantity > self.stock:
            raise ValueError("Ordered quantity is greater than available sto
        self.order_placed = True
        print("\nOrder Processing Thread")
        print("Order placed successfully!")
  except ValueError as e:
    print("Error:", e)
  finally:
# Inform stock thread that processing is finished
    self.event.set()
# Method to update stock
  def update_stock(self):
    self.event.wait()
    if self.order_placed:
      self.stock = self.stock - self.quantity
      print("\nStock Update Thread")
      print("Stock updated successfully!")
# Method to display order  
  def display_order(self):
    print("\n----- Order Details -----")  
    print("Order ID:", self.order_id)
    print("Product Name:", self.product)
    print("Quantity:", self.quantity)
   print("Available Stock:", self.stock)
try:
    # Accept order details
    oid = input("Enter Order ID: ")
    product = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))
    if product.strip() == "":
        raise ValueError("Product name cannot be empty!")
    if stock < 0:
        raise ValueError("Stock cannot be negative!")
    # Create order object
    order = Order(oid, product, quantity, stock)
    # Create two threads
    t1 = threading.Thread(target=order.place_order)
    t2 = threading.Thread(target=order.update_stock)
    # Start threads
    t1.start()
    t2.start()
    # Wait for both threads
    t1.join()
    t2.join()
    # Display updated order
    order.display_order()
except ValueError as e:
    print("Error:", e)
except Exception as e:
    print("Something went wrong:", e)

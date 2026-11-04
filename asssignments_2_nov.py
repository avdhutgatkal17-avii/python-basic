
# Q2: Linear Queue Operations

queue = []

def enqueue():
    element = input("Enter element to enqueue: ")
    queue.append(element)
    print(element, "inserted into queue")

def dequeue():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        element = queue.pop(0)
        print("Deleted element:", element)

def display():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        print("Queue elements:", queue)

def reverse_queue():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        stack = []

        while len(queue) > 0:
            stack.append(queue.pop(0))

        while len(stack) > 0:
            queue.append(stack.pop())

        print("Queue reversed successfully")

def merge_queues():
    queue2 = []

    n = int(input("Enter number of elements in second queue: "))

    for i in range(n):
        element = input("Enter element: ")
        queue2.append(element)

    merged_queue = queue + queue2

    print("First Queue:", queue)
    print("Second Queue:", queue2)
    print("Merged Queue:", merged_queue)

def identical_queues():
    queue2 = []

    n = int(input("Enter number of elements in second queue: "))

    for i in range(n):
        element = input("Enter element: ")
        queue2.append(element)

    if queue == queue2:
        print("Both queues are Identical")
    else:
        print("Both queues are Not Identical")

while True:
    print("\n----- QUEUE MENU -----")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Reverse Queue using Stack")
    print("5. Merge Two Queues")
    print("6. Check Identical Queues")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        enqueue()
    elif choice == 2:
        dequeue()
    elif choice == 3:
        display()
    elif choice == 4:
        reverse_queue()
    elif choice == 5:
        merge_queues()
    elif choice == 6:
        identical_queues()
    elif choice == 7:
        print("Exiting Queue Program")
        break
    else:
        print("Invalid Choice")

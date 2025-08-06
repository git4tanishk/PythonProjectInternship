is_running = True
list1 = []

def new_task():
    task = input("Please enter a task: ")
    print(f"Task: '{task}' added to the list")
    list1.append(task)

def delete_task():
    if not list1:
        print("There are no tasks currently!")
        return

    while True:
        print("Current Tasks:")
        idx_values = []
        for i, task in enumerate(list1):
            print(f"#{i+1}. {task}")
            idx_values.append(i+1)

        try:
            delete_idx = int(input("Enter the index to delete: "))
            if delete_idx not in idx_values:
                print("Invalid input! Index not in range.")
            else:
                list1.pop(delete_idx - 1)
                break
        except ValueError:
            print("Please enter a valid number!")

def list_task():
    if not list1:
        print("There are no tasks currently!")
    else:
        for i, task in enumerate(list1):
            print(f"#{i+1}. {task}")

if __name__ == '__main__':
    menu = """
Please select one of the following options:
------------------------------
1. Add a new task
2. Delete a task
3. List tasks
4. Quit
------------------------------
"""
    while is_running:
        print(menu)
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                new_task()
            elif choice == 2:
                delete_task()
            elif choice == 3:
                list_task()
            elif choice == 4:
                is_running = False
            else:
                print("Invalid input! Choose 1-4.")
        except ValueError:
            print("Please enter a number (1-4)!")
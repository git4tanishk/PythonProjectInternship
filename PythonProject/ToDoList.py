is_running=True
list1=[]

def new_task():
    task=input("Please enter a task : ")
    print(f"Task : '{task}' added to the list")
    list1.append(task)

def delete_task():
    idx_value=[]
    delete_loop=True
    if not list1:
        print("There are no task currently! ")
    else:
        while delete_loop:
            print("Current Tasks: ")
            for i,task in enumerate(list1):
                print(f"#{i+1}. {task}")
                idx_value.append(i+1)
        
            delete_idx=int(input("Enter the index to delete : "))
            if delete_idx not in idx_value:
                print("invalid input! not in range")
            else:
                # print(f"value of delete index=> {delete_idx}")
                # print(f"value of i index=> {i+1}")
                list1.pop(delete_idx-1)
                delete_loop=False
            

def list_task():
    if not list1:
        print("There are no task currently! ")
    else:
        for i,task in enumerate(list1):
            print(f"#{i+1}. {task}")




if __name__=='__main__':
    while is_running:
        print("Please select one of the folowing options")
        print("-"*30)
        print("1.Add a new task")
        print("2.Deleted a task")
        print("3.List tasks")
        print("4.Quit")
        print('-'*30)
        choice=int(input("Enter your choice : "))
        if choice==1:
            new_task()
        elif choice==2:
            delete_task()
        elif choice==3:
            list_task()
        elif choice==4:
            is_running=False
        else:
            print("Invalid input!!")


def task():
    print("---WELCOME OUR TO-DO APP---")
    tasks=[]
    total_task=int(input("Enter the number of tasks: "))
    for i in range(0,total_task):
        task_val=input("Enter the task: ")
        tasks.append(task_val)
    print(tasks)

    while True:
        operation=int(input("1.Add\n2.Update\n3.Remove\n4.View\n5.Stop/Exit\n : "))
        if operation==1:
            new_task=input("Enter the new task: ")
            tasks.append(new_task)

        elif operation==2:
            update=input("enter the task which one you update:")
            if update in tasks:
                new_val=input("updated value: ")
                index=tasks.index(update)
                tasks[index]=new_val
        elif operation==3:
            remove=input("enter the task which one you remove:")
            if remove in tasks:
                tasks.remove(remove)
        elif operation==4:
            print(tasks)
        elif operation==5:
            print("Close the program...")
            break




task()
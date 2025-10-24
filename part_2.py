# TO-DO LIST MANAGER

import json
import os

tasks_file = 'tasks.json'

def load_tasks():
    if os.path.exists(tasks_file):
        with open(tasks_file, 'r') as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(tasks_file, 'w') as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    desc = input("Enter task description: ")
    task_id = max([task["id"] for task in tasks], default=0) + 1
    tasks.append({"id": task_id, "description": desc, "completed": False})
    save_tasks(tasks)
    print("Task added successfully")

def view_task(tasks):
    if not tasks:
        print("No tasks available")
        return
    for task in tasks:
        status= "Completed" if task["completed"] else "Pending"
        print(f"{task['id']}.{task['description']} - {status}")

def complete_task(tasks):
    task_id = int(input("Enter task ID: "))
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("Task marked is completed")
            return
        print("Invalid task mentioned")

def delete_task(tasks):
    task_id =int(input("Enter the task id: "))
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task is DELETED!")
            return
        print("Invalid task mentioned")

def main():
    tasks = load_tasks()
    while True:
        print("To-Do List Manager"
        " ----------------")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. EXIT")
        choice = int(input("Enter your choice:"))

        if choice == 1:
            add_task(tasks)
        elif choice == 2:
            view_task(tasks)
        elif choice == 3:
            complete_task(tasks)
        elif choice == 4:
            delete_task(tasks)
        elif choice == 5:
            print("Ending the program :)")
            break
        else:
            print("Invalid choice entered!!!!!")

if __name__ == "__main__":
    main()
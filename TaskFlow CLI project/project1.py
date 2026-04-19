import json
import os

File_name = 'tasks.json'

def load_tasks():
    if not os.path.exists(File_name):
        return []
    try:
        with open(File_name, 'r') as file:
            return json.load(file)
    except json.JSONDecoder:
        return []
def save_tasks(tasks):
    with open(File_name, 'w') as file:
        json.dump(tasks, file, indent=4)

def add_choice(tasks):
    title = input("Enter your task's title: ").strip()
    if not title:
        print("Task title is required. It can not be empty.")
        return
    task = {'title': title, 'completed': False}
    tasks.append(task)
    print('Task added.')

def view_choice(tasks):
    if not tasks:
        print('No tasks found.')
        return
    print('\n Your tasks:')
    for i,task in  enumerate(tasks,start=1):
        status = 'completed' if task['completed'] else 'incomplete'
        print(f'{i}. {task["title"]} - {task["completed"]}')
def complete_choice(tasks):
    view_choice(tasks)
    try:
        index = int(input("Enter task number or index to complete: "))-1
        tasks[index]['completed'] = True
        save_tasks(tasks)
        print('Task Marked as completed.')
    except (ValueError, IndexError):
        print('Invalid input.')

def delete_choice(tasks):
    view_choice(tasks)
    try:
        index = int(input("Enter task number or index to delete: "))-1

        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f'Task removed.{removed["title"]}')
    except (ValueError, IndexError):
        print('Invalid input.')
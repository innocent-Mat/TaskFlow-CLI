import project1 as project
from project1 import load_tasks

load_tasks()
def main():
    tasks = project.load_tasks()
    while True:
        print("\n=========TASK MANAGER=================")
        print("1. Add Tasks")
        print("2. view Tasks")
        print("3. complete Tasks")
        print("4. Delete Tasks")
        print("5. Quit")

        choice = input("Enter your choice: ")
        try:
            choice = int(choice)
        except ValueError:
            print("Invalid Choice")
            main()
        if choice == 1:
            project.add_choice(tasks)
        elif choice == 2:
            project.view_choice(tasks)
        elif choice == 3:
            project.complete_choice(tasks)
        elif choice == 4:
            project.delete_choice(tasks)
        elif choice == 5:
            print("Thank you for using this program")
            quit()
        else:
            print("Invalid Choice")
if __name__ == '__main__':
    main()

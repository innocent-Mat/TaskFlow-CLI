 PyTask Manager (CLI)

A simple and efficient Command-Line Task Manager built with Python. This application allows users to manage their daily tasks by adding, viewing, completing, and deleting tasks. All tasks are stored persistently using a JSON file.

🚀 Features
   Add new tasks
   View all tasks
   Mark tasks as completed
   Delete tasks
💾 Persistent storage using JSON
🖥️ Simple and interactive CLI interface
🛠️ Technologies Used
Python 3
JSON (for data storage)
OS module (file handling)
📂 Project Structure
PyTask-Manager/
│
├── project1.py        # Core functions (add, view, complete, delete)
├── main.py            # Main program loop
├── tasks.json         # Stores tasks (auto-created)
└── README.md          # Project documentation
⚙️ Installation & Setup
Clone the repository:
Navigate into the project folder:
cd pytask-manager
Run the program:
python main.py
📖 Usage

Once you run the program, you will see a menu:

========= TASK MANAGER =========
1. Add Tasks
2. View Tasks
3. Complete Tasks
4. Delete Tasks
5. Quit
Enter a number to choose an action
Follow the prompts to manage your tasks
💡 Example
Enter your choice: 1
Enter your task's title: Finish assignment
Task added.
Your tasks:
1. Finish assignment - incomplete

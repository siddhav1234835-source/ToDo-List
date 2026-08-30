# To-Do List Application

# Project Overview

The To-Do List Application is a console-based task management application developed using Python. The application is designed to help users create, organize, update, search, and manage their daily tasks through a simple command-line interface.

The project started with the basic requirements of creating a To-Do List application that can add, remove, and view tasks and store them permanently using file handling. It has been enhanced with additional features such as task completion, task editing, searching, filtering, priority management, due dates, task statistics, and persistent JSON storage.

The application is completely console-based and does not require any external libraries or paid software. It is suitable for beginners who want to understand how Python programming concepts can be combined to create a practical real-world application.

# Project Objective

The main objective of this project is to create a simple but powerful To-Do List Manager using Python.

The application allows users to:

- Add new tasks
- View existing tasks
- Remove tasks
- Edit tasks
- Mark tasks as completed
- Search for tasks
- Filter tasks
- Assign priorities
- Set due dates
- View task statistics
- Clear all tasks
- Save tasks permanently

The project demonstrates important Python concepts including lists, dictionaries, functions, loops, conditional statements, file handling, JSON, string manipulation, exception handling, and date validation.

# Features

## Add Tasks

Users can add a new task by entering a task name.

Each task can have:

- Task title
- Priority
- Due date
- Completion status

## View Tasks
The application displays all saved tasks with their task number, completion status, priority, and due date.

## Remove Tasks
Users can remove a task by entering its task number.
The application automatically saves the updated task list after removing the task.

## Mark Tasks as Completed
Users can mark a pending task as completed.
The task status changes from:

    [ ]

to:

    [✓]

The completed status is automatically saved.
\
## Edit Tasks
Users can edit an existing task without deleting and recreating it.
The application allows users to change:

- Task title
- Priority
- Due date
The user can press Enter to keep the existing value.
This makes the application more flexible and user-friendly.

## Search Tasks
Users can search for tasks by entering a keyword.
The search is case-insensitive.

## Filter Tasks
Users can filter tasks according to their completion status.
Available options:
    1. Show Pending Tasks
    2. Show Completed Tasks
This allows users to focus only on the tasks they need to complete or review the tasks they have already finished.

## Task Priority
Each task can have one of three priority levels:
- High
- Medium
- Low
Priority helps users identify which tasks are more important.

## Due Dates
Users can optionally assign a due date to each task.
The application uses the following date format:

    YYYY-MM-DD

The application validates the date entered by the user.
If no due date is required, the user can simply press Enter.

## Task Statistics
The application provides a statistics section that gives users an overview of their tasks.
It displays:

- Total tasks
- Completed tasks
- Pending tasks
- High-priority tasks
- Medium-priority tasks
- Low-priority tasks
- Completion percentage

Example:

    ========================================
                 STATISTICS
    ========================================

    Total Tasks       : 10
    Completed Tasks   : 6
    Pending Tasks     : 4

    Priority:
    High              : 3
    Medium            : 5
    Low               : 2

    Completion Rate   : 60.0%
    
## Clear All Tasks
Users can delete all tasks at once.
Before deleting the tasks, the application asks for confirmation.

Example:

    Are you sure you want to delete ALL tasks? (yes/no):

If the user enters `yes`, all tasks are removed.
If the user enters anything else, the operation is cancelled.
This confirmation helps prevent accidental deletion.

## Persistent Data Storage
The application uses a JSON file named:

    tasks.json

to store task information permanently.
Each task contains information such as:
- Title
- Priority
- Due date
- Completion status

When the program starts, it automatically loads previously saved tasks from `tasks.json`.
When a task is added, edited, completed, or removed, the updated information is saved automatically.
Therefore, tasks remain available even after closing and reopening the application.

## Technologies Used

### Python
Python is the main programming language used to develop this project.

### JSON
JSON is used to store task information in a structured and readable format.

### File Handling
File handling is used to save and load task information.

### Lists
Lists are used to store multiple tasks in memory.

### Dictionaries
Each task is represented as a dictionary containing its title, priority, due date, and completion status.

### Functions
The application is divided into multiple functions to keep the code organized and easy to understand.

### Exception Handling
Exception handling is used to prevent the application from crashing because of invalid input or file problems.

### Datetime
The datetime module is used to validate task due dates.

## 📁 Project Structure

    Task-2-ToDo-List/
    │
    ├── todo.py
    ├── tasks.json
    └── README.md

### todo.py
Contains the complete Python source code for the application.

### tasks.json
Stores the tasks permanently. The file is automatically created by the application.

### README.md
Contains the documentation and information about the project.

## Application Menu
When the application starts, the following menu is displayed:

    ==================================================
                 ADVANCED TO-DO LIST
    ==================================================
    1.  View Tasks
    2.  Add Task
    3.  Remove Task
    4.  Mark Task Completed
    5.  Edit Task
    6.  Search Tasks
    7.  Filter Tasks
    8.  Task Statistics
    9.  Clear All Tasks
    10. Exit
    ==================================================
    Enter your choice (1-10):

The user can select any operation by entering the corresponding number.

## How to Run the Project

### Step 1: Install Python
Make sure Python is installed on your computer.
Check the installed Python version using:

    python --version

If that does not work on Windows, try:

    py --version

### Step 2: Open the Project
Open the project folder in Visual Studio Code.
The folder should contain:

    todo.py
    README.md

The `tasks.json` file will be created automatically when tasks are saved.

### Step 3: Open the Terminal
In VS Code, select:

    Terminal → New Terminal

### Step 4: Run the Program
Run:

    python todo.py

On Windows, you can also use:

    py todo.py

## Testing
The application should be tested before submitting the project.

### Test 1: Add Task
Select:

    2

Enter a task and verify that:

    Task added successfully!

is displayed.

### Test 2: View Tasks
Select:

    1

Verify that the task you added is displayed.

### Test 3: Complete Task
Select:

    4

Enter the task number.
Verify that the task changes from:

    [ ]

to:

    [✓]

### Test 4: Edit Task
Select:

    5

Select a task and modify its information.
Verify that the updated task is displayed.

### Test 5: Search Task
Select:

    6

Enter a keyword.
Verify that matching tasks are displayed.

### Test 6: Filter Tasks
Select:

    7

Choose either:

    1. Show Pending Tasks

or:

    2. Show Completed Tasks

Verify that the correct tasks are displayed.

### Test 7: Statistics
Select:

    8

Verify that the application displays:
- Total tasks
- Completed tasks
- Pending tasks
- Priority information
- Completion percentage

### Test 8: Remove Task

Select:

    3

Enter the task number.
Verify that the task is removed successfully.

---

### Test 9: Persistent Storage
Add one or more tasks and close the application.
Run the application again:

    python todo.py

Verify that the previously saved tasks are still displayed.
This confirms that the persistent storage functionality is working correctly.

## 🛡️ Error Handling
The application includes input validation and error handling.

### Empty Task
If the user does not enter a task:

    Task cannot be empty.

### Invalid Menu Choice
If the user enters an invalid menu option:

    Invalid choice. Please select 1-10.

### Invalid Task Number
If the user enters a task number that does not exist:

    Invalid task number.

### Invalid Date
If an incorrect date is entered:

    Invalid date format. Due date set to None.

### Missing File
If `tasks.json` does not exist, the application automatically starts with an empty task list.

### Invalid JSON
If the JSON file contains invalid information, the application handles the error and starts with an empty task list instead of immediately crashing.

## Python Concepts Demonstrated
This project demonstrates the following Python programming concepts:

### Variables
Variables are used to store user input and application data.

### Lists
Lists are used to store multiple task objects.

### Dictionaries
Dictionaries are used to represent individual tasks.

Example:

    task = {
        "title": "Learn Python",
        "priority": "High",
        "due_date": "2026-09-05",
        "completed": False
    }

### Functions

Functions are used to separate different parts of the application.

Examples include:

    load_tasks()
    save_tasks()
    view_tasks()
    add_task()
    remove_task()
    complete_task()
    edit_task()
    search_tasks()
    filter_tasks()
    show_statistics()
    clear_tasks()

### Loops
A while loop continuously displays the application menu until the user chooses Exit.

### Conditional Statements
if, elif, and else statements are used to process different user choices.

### File Handling
The application reads and writes task data to a file.

### JSON
JSON provides a structured way to store task data.

### Exception Handling
try and except blocks are used to handle errors safely.

### String Manipulation
Methods such as `.strip()` and `.lower()` are used to process user input.

### Date Validation
The datetime module validates user-provided due dates.

## Learning Outcomes
After completing this project, the following skills are demonstrated:
- Understanding Python lists
- Understanding dictionaries
- Creating and using functions
- Using loops
- Using conditional statements
- Handling user input
- Reading and writing files
- Working with JSON
- Handling exceptions
- Validating dates
- Performing string manipulation
- Organizing a Python project
- Creating a console-based application
- Implementing persistent storage
- Testing and debugging an application
- Creating project documentation

## Advantages
The To-Do List Application provides several advantages:
1. Simple console-based interface.
2. Easy task management.
3. Persistent data storage.
4. Priority management.
5. Due-date support.
6. Task searching.
7. Task filtering.
8. Completion tracking.
9. Task statistics.
10. Input validation.
11. Organized Python code.
12. Easy to extend with additional features.
    
## Future Improvements

The application can be further improved by adding:

- User authentication
- Multiple user accounts
- Task categories
- Task reminders
- Notification system
- Calendar integration
- Graphical User Interface using Tkinter
- Web application using Flask or Django
- SQLite database
- Cloud storage
- Mobile application
- Task synchronization
- CSV export
- CSV import
- Sorting by priority
- Sorting by due date
- Recurring tasks
These improvements could transform the current console-based application into a complete task management platform.

## Internship Task Information

**Task:** Task 2 – Create a To-Do List Application
**Project Type:** Console-based Application
**Programming Language:** Python
**Storage:** JSON File
**Main Concepts:** File Handling, Lists, String Manipulation
**Purpose:** Python Developer Internship Project
The project fulfills the core requirement of creating a persistent console-based To-Do application with task management functionality.

## License
This project was created for educational and internship purposes.
The code can be used for learning, practice, and further development.

## Acknowledgment
This project was developed as part of a Python Developer Internship task.
The project provided an opportunity to practice Python programming and apply fundamental concepts to a practical application.
The development process included writing the program, testing its functionality, handling errors, storing data persistently, and documenting the project.

## Conclusion
The  To-Do List Application is a practical Python project that demonstrates how fundamental programming concepts can be combined to create a useful application.
The application provides complete task management functionality including adding, viewing, editing, removing, searching, filtering, and completing tasks. It also supports priorities, due dates, statistics, and persistent JSON storage.
Through this project, important Python concepts such as lists, dictionaries, functions, loops, conditional statements, file handling, JSON, exception handling, string manipulation, and date validation are demonstrated.

The project also provides a strong foundation for future development into a graphical, web-based, database-driven, or cloud-based task management application.

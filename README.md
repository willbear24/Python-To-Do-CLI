# Python CLI To-Do App

## About 

A simple command-line to-do list application written in Python for Coding Temple.  
You can add tasks, view tasks, and delete tasks from a numbered list through a menu-driven interface.

## What the project does

- Shows a menu with 4 options:
	1. Add Tasks
	2. View Tasks
	3. Delete Tasks
	4. Quit
- Lets users add multiple tasks in one session.
- Displays tasks as a numbered list for readability.
- Lets users delete tasks by entering the task number.
- Handles invalid input (non-numbers, out-of-range values, empty task names).
- Handles `Ctrl + C` (`KeyboardInterrupt`) gracefully by printing a goodbye message and exiting cleanly.

## Things I learned

This was a pretty fun project to build. I find coding in Python to be way more intuitive than, say, JavaScript. The plaintext entries really help me understand what is going on. That being said, I did solidify a lot of knowledge and put my skills to the test during this assignment. Here are some of the key things I learned/solidified during the coding of this project. 
- How to break a program into focused functions (`add_tasks`, `view_tasks`, `delete_tasks`, `menu`).
- How to use `while True` loops with `break` to control CLI flow.
- How `.strip()` and `.lower()` make user input handling cleaner.
- How to validate numeric menu/list input using `try/except ValueError`.
- How Python list indexing works, and why this check matters:
	- `0 <= task_index < len(tasks)`
- How to use `.append()` to add items and `.pop(index)` to remove specific items.
- How and why to use:
	- `if __name__ == "__main__":` to start a script only when run directly.
	- `import sys` and `sys.exit()` for clean exits.
	- `except KeyboardInterrupt` to avoid crashing on `Ctrl + C`.

Thanks!


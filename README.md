# 📋 Simple To-Do List Application

A command-line to-do list application built with Python that features persistent storage using JSON. Perfect for managing daily tasks with a clean, user-friendly interface.

## ✨ Features

- ✅ **Add Tasks**: Create new tasks with descriptions
- 👀 **View Tasks**: Display all tasks with status and creation time
- ✅ **Complete Tasks**: Mark tasks as completed
- 🗑️ **Delete Tasks**: Remove unwanted tasks
- 💾 **Persistent Storage**: Tasks are saved to JSON file and persist between sessions
- 🚀 **Clean Interface**: Easy-to-use menu-driven interface with emojis

## 🛠️ Requirements

- Python 3.6 or higher
- No external dependencies required (uses built-in libraries)

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/craftedcode45/todo-list-python.git
   cd todo-list-python
   ```

2. **Run the application:**
   ```bash
   python todo.py
   ```

3. **Use the menu options:**
   - `1` - Add a new task
   - `2` - View all tasks
   - `3` - Mark a task as completed
   - `4` - Delete a task
   - `5` - Exit the application

## 📝 Example Usage

```
🚀 Simple To-Do List Application
1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Exit

Choose an option (1-5): 1
Enter task description: Learn Python JSON handling
✅ Task added: Learn Python JSON handling

Choose an option (1-5): 2

📋 Your To-Do List:
--------------------------------------------------
⭕ [1] Learn Python JSON handling
   Created: 2025-09-22 19:57:30
--------------------------------------------------
```

## 📁 File Structure

```
todo-list-python/
│
├── todo.py          # Main application file
├── README.md        # Project documentation
├── .gitignore       # Git ignore rules
└── tasks.json       # Generated file for storing tasks (created automatically)
```

## 🔧 How It Works

### Data Persistence
The application uses JSON to store tasks persistently:
- Tasks are automatically saved to `tasks.json` after every operation
- When you restart the application, all previous tasks are loaded
- Each task includes: ID, description, completion status, and creation timestamp

### Task Structure
```json
{
  "id": 1,
  "description": "Complete Python project",
  "completed": false,
  "created_at": "2025-09-22 19:57:30"
}
```

## 🎯 Learning Objectives

This project demonstrates:
- **File I/O Operations**: Reading from and writing to files
- **JSON Handling**: Using `json.load()` and `json.dump()`
- **Object-Oriented Programming**: Class-based design
- **Error Handling**: Managing file operations and user input
- **User Interface**: Creating an interactive command-line menu
- **Data Persistence**: Maintaining data across program sessions

## 🚀 Future Enhancements

- [ ] Add task priorities (High, Medium, Low)
- [ ] Implement task categories/tags
- [ ] Add due dates and reminders
- [ ] Export tasks to different formats (CSV, TXT)
- [ ] Add task search functionality
- [ ] Create a web-based interface

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**CraftedCoder** - [GitHub Profile](https://github.com/craftedcode45)

---

⭐ If you found this project helpful, please give it a star on GitHub!
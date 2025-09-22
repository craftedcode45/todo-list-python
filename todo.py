import json
import os
from datetime import datetime

class TodoList:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        with open(self.filename, 'w') as file:
            json.dump(self.tasks, file, indent=2)
    
    def add_task(self, description):
        """Add a new task"""
        task = {
            'id': len(self.tasks) + 1,
            'description': description,
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task added: {description}")
    
    def view_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print("📝 No tasks found!")
            return
        
        print("\n📋 Your To-Do List:")
        print("-" * 50)
        for task in self.tasks:
            status = "✅" if task['completed'] else "⭕"
            print(f"{status} [{task['id']}] {task['description']}")
            print(f"   Created: {task['created_at']}")
        print("-" * 50)
    
    def complete_task(self, task_id):
        """Mark a task as completed"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                self.save_tasks()
                print(f"✅ Task {task_id} marked as completed!")
                return
        print(f"❌ Task {task_id} not found!")
    
    def delete_task(self, task_id):
        """Delete a task"""
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                removed_task = self.tasks.pop(i)
                self.save_tasks()
                print(f"🗑️ Task deleted: {removed_task['description']}")
                return
        print(f"❌ Task {task_id} not found!")
    
    def show_menu(self):
        """Display the main menu"""
        print("\n🚀 Simple To-Do List Application")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        return input("\nChoose an option (1-5): ").strip()

def main():
    todo = TodoList()
    
    while True:
        choice = todo.show_menu()
        
        if choice == '1':
            description = input("Enter task description: ").strip()
            if description:
                todo.add_task(description)
            else:
                print("❌ Task description cannot be empty!")
        
        elif choice == '2':
            todo.view_tasks()
        
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to complete: "))
                todo.complete_task(task_id)
            except ValueError:
                print("❌ Please enter a valid task ID!")
        
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                todo.delete_task(task_id)
            except ValueError:
                print("❌ Please enter a valid task ID!")
        
        elif choice == '5':
            print("👋 Goodbye! Thanks for using the To-Do List App!")
            break
        
        else:
            print("❌ Invalid option! Please choose 1-5.")

if __name__ == "__main__":
    main()
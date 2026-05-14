import json
import os
from datetime import datetime
from tabulate import tabulate
import calendar
from colorama import init, Fore, Back, Style

# Initialize colorama
init(autoreset=True)

class Task:
    def __init__(self, task_id, date, time, description, completed=False):
        self.id = task_id
        self.date = date
        self.time = time
        self.description = description
        self.completed = completed
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date,
            "time": self.time,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["date"],
            data["time"],
            data["description"],
            data.get("completed", False)
        )

class TodoApp:
    def __init__(self):
        self.tasks_file = "tasks.json"
        self.tasks = self.load_tasks()
        self.current_year = datetime.now().year
        self.current_month = datetime.now().month
        self.current_date = datetime.now().strftime("%Y-%m-%d")
        
    def load_tasks(self):
        """Load tasks from JSON file"""
        try:
            if os.path.exists(self.tasks_file):
                with open(self.tasks_file, 'r') as f:
                    data = json.load(f)
                    return [Task.from_dict(task) for task in data]
            return []
        except Exception as e:
            print(f"{Fore.RED}Error loading tasks: {e}")
            return []
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        try:
            with open(self.tasks_file, 'w') as f:
                json.dump([task.to_dict() for task in self.tasks], f, indent=4)
        except Exception as e:
            print(f"{Fore.RED}Error saving tasks: {e}")
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_calendar(self):
        """Display calendar with tasks highlighted"""
        self.clear_screen()
        
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}📅 TO-DO LIST CALENDAR APPLICATION")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}Today: {self.current_date}")
        print(f"{Fore.CYAN}{'-'*60}")
        
        # Display calendar for current month
        cal = calendar.monthcalendar(self.current_year, self.current_month)
        month_name = calendar.month_name[self.current_month]
        
        print(f"{Fore.YELLOW}{month_name} {self.current_year}")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.WHITE} Mon   Tue   Wed   Thu   Fri   Sat   Sun")
        print(f"{Fore.CYAN}{'-'*60}")
        
        today = datetime.now()
        
        for week in cal:
            week_str = ""
            for day in week:
                if day == 0:
                    week_str += "      "
                else:
                    date_str = f"{self.current_year}-{self.current_month:02d}-{day:02d}"
                    tasks_on_day = [t for t in self.tasks if t.date == date_str and not t.completed]
                    completed_tasks = [t for t in self.tasks if t.date == date_str and t.completed]
                    
                    # Determine color based on task status
                    if date_str == today.strftime("%Y-%m-%d"):
                        # Today's date - highlight with cyan background
                        if tasks_on_day:
                            # Today with pending tasks - RED
                            day_str = f"{Back.RED}{Fore.WHITE}[{day:2}]{Style.RESET_ALL} "
                        elif completed_tasks:
                            # Today with completed tasks - GREEN
                            day_str = f"{Back.GREEN}{Fore.WHITE}[{day:2}]{Style.RESET_ALL} "
                        else:
                            # Today with no tasks - CYAN
                            day_str = f"{Back.CYAN}{Fore.BLACK}[{day:2}]{Style.RESET_ALL} "
                    else:
                        # Other dates
                        if tasks_on_day:
                            # Pending tasks - RED
                            day_str = f"{Fore.RED}{Back.LIGHTBLACK_EX}[{day:2}]{Style.RESET_ALL} "
                        elif completed_tasks:
                            # Completed tasks - GREEN
                            day_str = f"{Fore.GREEN}{Back.LIGHTBLACK_EX}[{day:2}]{Style.RESET_ALL} "
                        else:
                            # No tasks - normal
                            day_str = f"{Fore.WHITE}{day:3}   "
                    
                    week_str += day_str
            print(week_str)
        
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}LEGEND:")
        print(f"  {Fore.RED}[Red] {Fore.WHITE}= Date with pending tasks")
        print(f"  {Fore.GREEN}[Green] {Fore.WHITE}= Date with completed tasks only")
        print(f"  {Fore.CYAN}[Cyan] {Fore.WHITE}= Today's date")
        print(f"  {Fore.WHITE}Normal = No tasks")
        print(f"{Fore.CYAN}{'='*60}")
        
    def display_menu(self):
        """Display main menu"""
        print(f"\n{Fore.YELLOW}MAIN MENU")
        print(f"{Fore.CYAN}{'-'*40}")
        print(f"{Fore.GREEN}1. Select Date (View/Manage Tasks)")
        print(f"{Fore.GREEN}2. Add New Task")
        print(f"{Fore.GREEN}3. View All Tasks")
        print(f"{Fore.GREEN}4. Navigate Calendar")
        print(f"{Fore.GREEN}5. View Pending Tasks")
        print(f"{Fore.GREEN}6. View Completed Tasks")
        print(f"{Fore.RED}7. Exit")
        print(f"{Fore.CYAN}{'-'*40}")
        
        try:
            choice = int(input(f"{Fore.WHITE}Enter your choice (1-7): "))
            return choice
        except ValueError:
            print(f"{Fore.RED}Invalid input! Please enter a number.")
            return None
    
    def add_task(self):
        """Add a new task"""
        self.clear_screen()
        
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}➕ ADD NEW TASK")
        print(f"{Fore.CYAN}{'='*60}")
        
        # Get task details
        date = input(f"{Fore.WHITE}Enter date (YYYY-MM-DD) or press Enter for today ({self.current_date}): ")
        if not date:
            date = self.current_date
        
        time_input = input(f"{Fore.WHITE}Enter time (HH:MM, 24-hour format): ")
        
        description = input(f"{Fore.WHITE}Enter task description: ")
        
        # Generate task ID
        task_id = max([t.id for t in self.tasks], default=0) + 1
        
        # Create and save task
        new_task = Task(task_id, date, time_input, description, False)
        self.tasks.append(new_task)
        self.save_tasks()
        
        print(f"{Fore.GREEN}✓ Task added successfully!")
        print(f"{Fore.CYAN}{'='*60}")
        input(f"{Fore.WHITE}Press Enter to continue...")
    
    def view_date_tasks(self, selected_date=None):
        """View tasks for a specific date"""
        self.clear_screen()
        
        if not selected_date:
            selected_date = input(f"{Fore.WHITE}Enter date to view (YYYY-MM-DD): ")
        
        date_tasks = [t for t in self.tasks if t.date == selected_date]
        
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}📋 TASKS FOR {selected_date}")
        print(f"{Fore.CYAN}{'='*60}")
        
        if not date_tasks:
            print(f"{Fore.WHITE}No tasks for this date.")
        else:
            table_data = []
            for task in date_tasks:
                status = f"{Fore.GREEN}✓ COMPLETED" if task.completed else f"{Fore.RED}✗ PENDING"
                status_color = Back.GREEN if task.completed else Back.RED
                table_data.append([
                    task.id,
                    task.time,
                    task.description[:50],
                    status
                ])
            
            headers = ["ID", "Time", "Description", "Status"]
            print(tabulate(table_data, headers=headers, tablefmt="grid"))
            
            # Statistics
            pending = len([t for t in date_tasks if not t.completed])
            completed = len([t for t in date_tasks if t.completed])
            print(f"\n{Fore.YELLOW}STATISTICS: {Fore.GREEN}{completed} completed, {Fore.RED}{pending} pending")
        
        print(f"{Fore.CYAN}{'='*60}")
        
        # Sub-menu for task operations
        if date_tasks:
            print(f"\n{Fore.YELLOW}TASK OPERATIONS")
            print(f"{Fore.GREEN}1. Mark task as completed")
            print(f"{Fore.GREEN}2. Mark task as pending")
            print(f"{Fore.GREEN}3. Delete task")
            print(f"{Fore.GREEN}4. Edit task")
            print(f"{Fore.GREEN}5. Back to calendar")
            
            try:
                choice = int(input(f"{Fore.WHITE}Enter choice (1-5): "))
                
                if choice == 1:
                    task_id = int(input(f"{Fore.WHITE}Enter task ID to mark as completed: "))
                    self.mark_task_completed(task_id, True)
                elif choice == 2:
                    task_id = int(input(f"{Fore.WHITE}Enter task ID to mark as pending: "))
                    self.mark_task_completed(task_id, False)
                elif choice == 3:
                    task_id = int(input(f"{Fore.WHITE}Enter task ID to delete: "))
                    self.delete_task(task_id)
                elif choice == 4:
                    task_id = int(input(f"{Fore.WHITE}Enter task ID to edit: "))
                    self.edit_task(task_id)
                elif choice == 5:
                    return
            except ValueError:
                print(f"{Fore.RED}Invalid input!")
        
        input(f"{Fore.WHITE}Press Enter to continue...")
    
    def mark_task_completed(self, task_id, completed=True):
        """Mark a task as completed or pending"""
        for task in self.tasks:
            if task.id == task_id:
                task.completed = completed
                self.save_tasks()
                status = "completed" if completed else "pending"
                print(f"{Fore.GREEN}✓ Task marked as {status}!")
                return
        
        print(f"{Fore.RED}Task not found!")
    
    def delete_task(self, task_id):
        """Delete a task"""
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self.save_tasks()
        print(f"{Fore.GREEN}✓ Task deleted successfully!")
    
    def edit_task(self, task_id):
        """Edit a task"""
        for task in self.tasks:
            if task.id == task_id:
                print(f"{Fore.YELLOW}Editing Task ID: {task_id}")
                print(f"{Fore.CYAN}{'-'*40}")
                
                print(f"{Fore.WHITE}Current description: {task.description}")
                new_desc = input(f"{Fore.WHITE}New description (press Enter to keep current): ")
                if new_desc:
                    task.description = new_desc
                
                print(f"{Fore.WHITE}Current time: {task.time}")
                new_time = input(f"{Fore.WHITE}New time (HH:MM, press Enter to keep current): ")
                if new_time:
                    task.time = new_time
                
                print(f"{Fore.WHITE}Current date: {task.date}")
                new_date = input(f"{Fore.WHITE}New date (YYYY-MM-DD, press Enter to keep current): ")
                if new_date:
                    task.date = new_date
                
                self.save_tasks()
                print(f"{Fore.GREEN}✓ Task updated successfully!")
                return
        
        print(f"{Fore.RED}Task not found!")
    
    def view_all_tasks(self):
        """View all tasks"""
        self.clear_screen()
        
        print(f"{Fore.CYAN}{'='*80}")
        print(f"{Fore.YELLOW}📋 ALL TASKS")
        print(f"{Fore.CYAN}{'='*80}")
        
        if not self.tasks:
            print(f"{Fore.WHITE}No tasks found.")
            print(f"{Fore.CYAN}{'='*80}")
            input(f"{Fore.WHITE}Press Enter to continue...")
            return
        
        # Sort tasks by date and time
        sorted_tasks = sorted(self.tasks, key=lambda x: (x.date, x.time))
        
        table_data = []
        for task in sorted_tasks:
            if task.completed:
                status = f"{Fore.GREEN}✓ COMPLETED"
                row_color = Fore.GREEN
            else:
                status = f"{Fore.RED}✗ PENDING"
                row_color = Fore.RED
            
            table_data.append([
                task.id,
                task.date,
                task.time,
                task.description[:40],
                status
            ])
        
        headers = ["ID", "Date", "Time", "Description", "Status"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        
        # Statistics
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t.completed])
        pending = total - completed
        
        print(f"\n{Fore.YELLOW}SUMMARY: {Fore.WHITE}{total} total tasks")
        print(f"{Fore.GREEN}Completed: {completed} ({completed/total*100:.1f}%)")
        print(f"{Fore.RED}Pending: {pending} ({pending/total*100:.1f}%)")
        
        print(f"{Fore.CYAN}{'='*80}")
        input(f"{Fore.WHITE}Press Enter to continue...")
    
    def view_pending_tasks(self):
        """View all pending tasks"""
        self.clear_screen()
        
        pending_tasks = [t for t in self.tasks if not t.completed]
        
        print(f"{Fore.CYAN}{'='*80}")
        print(f"{Fore.YELLOW}📋 PENDING TASKS")
        print(f"{Fore.CYAN}{'='*80}")
        
        if not pending_tasks:
            print(f"{Fore.GREEN}No pending tasks! Great job!")
            print(f"{Fore.CYAN}{'='*80}")
            input(f"{Fore.WHITE}Press Enter to continue...")
            return
        
        # Sort tasks by date and time
        sorted_tasks = sorted(pending_tasks, key=lambda x: (x.date, x.time))
        
        table_data = []
        for task in sorted_tasks:
            # Highlight tasks that are overdue
            task_date = datetime.strptime(task.date, "%Y-%m-%d")
            today = datetime.now()
            
            if task_date < today:
                date_display = f"{Fore.RED}{task.date} (OVERDUE)"
            elif task_date == today:
                date_display = f"{Fore.YELLOW}{task.date} (TODAY)"
            else:
                date_display = f"{Fore.WHITE}{task.date}"
            
            table_data.append([
                task.id,
                date_display,
                task.time,
                task.description[:50]
            ])
        
        headers = ["ID", "Date", "Time", "Description"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        
        print(f"\n{Fore.YELLOW}TOTAL PENDING TASKS: {Fore.RED}{len(pending_tasks)}")
        print(f"{Fore.CYAN}{'='*80}")
        input(f"{Fore.WHITE}Press Enter to continue...")
    
    def view_completed_tasks(self):
        """View all completed tasks"""
        self.clear_screen()
        
        completed_tasks = [t for t in self.tasks if t.completed]
        
        print(f"{Fore.CYAN}{'='*80}")
        print(f"{Fore.YELLOW}📋 COMPLETED TASKS")
        print(f"{Fore.CYAN}{'='*80}")
        
        if not completed_tasks:
            print(f"{Fore.WHITE}No completed tasks yet.")
            print(f"{Fore.CYAN}{'='*80}")
            input(f"{Fore.WHITE}Press Enter to continue...")
            return
        
        # Sort tasks by date and time
        sorted_tasks = sorted(completed_tasks, key=lambda x: (x.date, x.time))
        
        table_data = []
        for task in sorted_tasks:
            table_data.append([
                task.id,
                task.date,
                task.time,
                task.description[:50],
                task.created_at
            ])
        
        headers = ["ID", "Date", "Time", "Description", "Created At"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        
        print(f"\n{Fore.YELLOW}TOTAL COMPLETED TASKS: {Fore.GREEN}{len(completed_tasks)}")
        print(f"{Fore.CYAN}{'='*80}")
        input(f"{Fore.WHITE}Press Enter to continue...")
    
    def navigate_calendar(self):
        """Navigate through calendar months"""
        print(f"\n{Fore.YELLOW}CALENDAR NAVIGATION")
        print(f"{Fore.CYAN}{'-'*40}")
        print(f"{Fore.GREEN}1. Next Month")
        print(f"{Fore.GREEN}2. Previous Month")
        print(f"{Fore.GREEN}3. Go to Specific Month")
        print(f"{Fore.GREEN}4. Go to Today")
        print(f"{Fore.GREEN}5. Back to Main Menu")
        
        try:
            choice = int(input(f"{Fore.WHITE}Enter choice (1-5): "))
            
            if choice == 1:
                self.current_month += 1
                if self.current_month > 12:
                    self.current_month = 1
                    self.current_year += 1
            elif choice == 2:
                self.current_month -= 1
                if self.current_month < 1:
                    self.current_month = 12
                    self.current_year -= 1
            elif choice == 3:
                year = int(input(f"{Fore.WHITE}Enter year (YYYY): "))
                month = int(input(f"{Fore.WHITE}Enter month (1-12): "))
                if 1 <= month <= 12:
                    self.current_year = year
                    self.current_month = month
                else:
                    print(f"{Fore.RED}Invalid month!")
            elif choice == 4:
                today = datetime.now()
                self.current_year = today.year
                self.current_month = today.month
                print(f"{Fore.GREEN}Returned to current month!")
            elif choice == 5:
                return
        except ValueError:
            print(f"{Fore.RED}Invalid input!")
    
    def select_date_from_calendar(self):
        """Allow user to select a date from calendar view"""
        print(f"\n{Fore.YELLOW}SELECT DATE FROM CALENDAR")
        print(f"{Fore.CYAN}{'-'*40}")
        
        try:
            day = int(input(f"{Fore.WHITE}Enter day number from calendar: "))
            
            # Validate day
            date_str = f"{self.current_year}-{self.current_month:02d}-{day:02d}"
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
                self.view_date_tasks(date_str)
            except ValueError:
                print(f"{Fore.RED}Invalid date selected!")
                input(f"{Fore.WHITE}Press Enter to continue...")
        except ValueError:
            print(f"{Fore.RED}Invalid input!")
            input(f"{Fore.WHITE}Press Enter to continue...")
    
    def run(self):
        """Main application loop"""
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}🎯 WELCOME TO TO-DO LIST CALENDAR APPLICATION")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}Visual Task Management with Color-Coded Calendar")
        print(f"{Fore.CYAN}{'='*60}")
        
        # Show initial stats
        total = len(self.tasks)
        if total > 0:
            completed = len([t for t in self.tasks if t.completed])
            pending = total - completed
            print(f"{Fore.YELLOW}You have {total} tasks:")
            print(f"  {Fore.GREEN}{completed} completed")
            print(f"  {Fore.RED}{pending} pending")
        
        print(f"{Fore.CYAN}{'='*60}")
        input(f"{Fore.WHITE}Press Enter to start...")
        
        while True:
            try:
                # Display calendar
                self.display_calendar()
                
                # Display menu and get choice
                choice = self.display_menu()
                
                if choice == 1:
                    self.select_date_from_calendar()
                elif choice == 2:
                    self.add_task()
                elif choice == 3:
                    self.view_all_tasks()
                elif choice == 4:
                    self.navigate_calendar()
                elif choice == 5:
                    self.view_pending_tasks()
                elif choice == 6:
                    self.view_completed_tasks()
                elif choice == 7:
                    print(f"\n{Fore.GREEN}Thank you for using To-Do List Application!")
                    print(f"{Fore.CYAN}{'='*60}")
                    break
                else:
                    if choice is not None:
                        print(f"{Fore.RED}Invalid choice! Please try again.")
                        input(f"{Fore.WHITE}Press Enter to continue...")
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}\nExiting application...")
                break
            except Exception as e:
                print(f"{Fore.RED}An error occurred: {e}")
                input(f"{Fore.WHITE}Press Enter to continue...")

def main():
    app = TodoApp()
    app.run()

if __name__ == "__main__":
    main()
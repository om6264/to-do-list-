# To-Do List Calendar Application (CLI)

A command-line To-Do List application with visual calendar view and color-coded task indicators.

## Features

1. **Color-Coded Calendar View**:
   - Red background: Dates with pending tasks
   - Green background: Dates with only completed tasks
   - Cyan background: Today's date
   - White text: Dates with no tasks

2. **Task Management**:
   - Add tasks with date and time
   - Mark tasks as completed/pending
   - Edit task details (description, time, date)
   - Delete tasks
   - View tasks by specific date

3. **Task Views**:
   - View all tasks in a table
   - View only pending tasks
   - View only completed tasks
   - Task statistics and completion percentages

4. **Calendar Navigation**:
   - Navigate between months
   - Jump to specific month/year
   - Return to current month

5. **Data Persistence**:
   - All tasks automatically saved to JSON file
   - Tasks persist between application sessions

## Installation

1. Make sure you have Python 3.6+ installed
2. Install required packages:
```bash
pip install -r requirements.txt
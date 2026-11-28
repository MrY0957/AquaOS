
class TaskScheduler:

    def __init__(self):
        self.tasks = []

    def add_task(self, task, priority):

        if priority < 1:
            print("Priority must be at least 1!")
            return

        self.tasks.append((priority, task))
        self.tasks.sort(reverse=True)

        print("Task Added Successfully!")

    def show_tasks(self):

        if not self.tasks:
            print("No Tasks Available")
            return

        print("\n--- MISSION QUEUE ---")

        for priority, task in self.tasks:

            print(f"Task: {task} | Priority: {priority}")

    def execute_task(self):

        if not self.tasks:
            print("No Tasks Available to Execute")
            return None

        priority, task = self.tasks.pop(0)

        print("\nExecuting Mission:", task)
        print("Priority:", priority)

        return task

    def clear_tasks(self):

        self.tasks.clear()

        print("Task Queue Cleared!")

# Task class
class Task:

    all = []
    count = 0

    def __init__(self, title, assigned_to, project):
        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to
        self.project = project

        Task.count += 1
        self.id = Task.count

        Task.all.append(self)

        # Add this task to the project
        project.add_task(self)

    # Get the task title
    @property
    def title(self):
        return self._title

    # Set the task title
    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Task title cannot be empty")

        self._title = value    

    # Mark the task as completed
    def complete_task(self):
        self.status = "Completed"

    # Get all tasks
    @classmethod
    def get_all(cls):
        return cls.all

    # Display task details
    def __str__(self):
        return f"{self.title} - {self.status}"
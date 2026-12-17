# Project class
class Project:

    all = []
    count = 0

    def __init__(self, title, description, due_date, user):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user = user

        # Store tasks belonging to this project
        self.tasks = []

        Project.count += 1
        self.id = Project.count

        Project.all.append(self)

        # Add this project to the user
        user.add_project(self)

    # Get the project title 
    @property
    def title(self):
        return self._title

    # Set the project title
    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Project title cannot be empty")

        self._title = value   

    # Add a task to the project
    def add_task(self, task):
        self.tasks.append(task)

    # Get all projects
    @classmethod
    def get_all(cls):
        return cls.all

    # Display project details
    def __str__(self):
        return f"{self.title} - {self.description} - Due: {self.due_date}"        
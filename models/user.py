# Parent class for people
class Person:
    def __init__(self, name):
        self.name = name

# User class that inherits from Person
class User(Person):

    all = []
    count = 0

    def __init__(self, name, email):
        # Get the name from the parent class
        super().__init__(name)

        self.email = email
        self.projects = []

        User.count += 1
        self.id = User.count

        User.all.append(self)

    # Get the user's email
    @property
    def email(self):
        return self._email

    # Set the user's email
    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address")

        self._email = value   

    # Add a project to the user
    def add_project(self, project):
        self.projects.append(project)

    # Get all users
    @classmethod
    def get_all(cls):
        return cls.all

    # Display user details
    def __str__(self):
        return f"{self.name} - {self.email}"        

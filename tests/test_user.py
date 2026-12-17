
from models.user import User


# Test creating a user
def test_create_user():
    user = User("Samson", "samson@gmail.com")

    assert user.name == "Samson"
    assert user.email == "samson@gmail.com"


# Test updating a user's email
def test_update_email():
    user = User("John", "john@gmail.com")

    user.email = "newjohn@gmail.com"

    assert user.email == "newjohn@gmail.com"


# Test invalid email
def test_invalid_email():
    user = User("Mary", "mary@gmail.com")

    try:
        user.email = "wrongemail"
    except ValueError:
        assert True
    else:
        assert False

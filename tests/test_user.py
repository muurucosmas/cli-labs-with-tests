from models.user import User


def test_user_creation_and_project():
    user = User("Alice", "alice@example.com")
    user.add_project("CLI App")
    assert user.name == "Alice"
    assert user.email == "alice@example.com"
    assert user.projects == ["CLI App"]
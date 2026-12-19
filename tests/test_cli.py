import subprocess
import sys


def test_cli_add_user():
    result = subprocess.run(
        [sys.executable, "main.py", "add-user", "--name", "Alice", "--email", "alice@example.com"],
        capture_output=True,
        text=True,
    )
    assert "Alice" in result.stdout
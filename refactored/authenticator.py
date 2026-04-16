from typing import Optional

class Authenticator:
    """Handles user authentication."""
    def __init__(self, username: str = "admin", password: str = "12345"):
        """Initialize the authenticator with username and password.
        
        Args:
            username: The username for authentication (default: 'admin').
            password: The password for authentication (default: '12345').
        """
        self._username = username
        self._password = password

    def check(self, username: str, password: str) -> bool:
        """Check if the provided credentials are correct."""
        return username == self._username and password == self._password

    # Future: add password hashing, user management, etc.

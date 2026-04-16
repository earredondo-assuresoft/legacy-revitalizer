import unittest
from authenticator import Authenticator

class TestAuthenticator(unittest.TestCase):
    """Test cases for the Authenticator class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.auth = Authenticator()

    def test_correct_credentials(self):
        """Test that correct credentials pass authentication."""
        self.assertTrue(self.auth.check("admin", "12345"))

    def test_wrong_username(self):
        """Test that wrong username fails authentication."""
        self.assertFalse(self.auth.check("user", "12345"))

    def test_wrong_password(self):
        """Test that wrong password fails authentication."""
        self.assertFalse(self.auth.check("admin", "wrong"))

if __name__ == "__main__":
    unittest.main()

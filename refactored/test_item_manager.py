import unittest
from item_manager import ItemManager

class TestItemManager(unittest.TestCase):
    """Test cases for the ItemManager class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.manager = ItemManager()

    def test_add_and_show_item(self):
        """Test adding an item and retrieving it from the manager."""
        self.manager.add_item("test")
        items = self.manager.show_items()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['val'], "test")

    def test_save_items(self):
        """Test saving items to a file and verify the content."""
        self.manager.add_item("save_test")
        try:
            self.manager.save_items("test_data.txt")
            with open("test_data.txt", "r") as f:
                content = f.read()
            self.assertIn("save_test", content)
        finally:
            import os
            if os.path.exists("test_data.txt"):
                os.remove("test_data.txt")

if __name__ == "__main__":
    unittest.main()

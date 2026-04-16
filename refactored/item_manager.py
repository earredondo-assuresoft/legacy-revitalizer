from typing import List, Dict, Any
from datetime import datetime

class ItemManager:
    """Manages a collection of items."""
    def __init__(self):
        """Initialize the item manager with an empty items list."""
        self._items: List[Dict[str, Any]] = []

    def add_item(self, value: str) -> None:
        """Add a new item with the current timestamp."""
        item = {
            'id': len(self._items) + 1,
            'val': value,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self._items.append(item)

    def show_items(self) -> List[Dict[str, Any]]:
        """Return all items."""
        return self._items.copy()

    def save_items(self, filename: str = "data.txt") -> None:
        """Save items to a file."""
        try:
            with open(filename, "w") as f:
                f.write(str(self._items))
        except Exception as e:
            print(f"Error saving items: {e}")

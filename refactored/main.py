from authenticator import Authenticator
from item_manager import ItemManager

def main():
    """Main CLI loop for the item manager application."""
    auth = Authenticator()
    manager = ItemManager()

    username = input("User: ")
    password = input("Pass: ")
    if auth.check(username, password):
        print("Welcome")
        while True:
            cmd = input("What to do? (add/show/save/exit): ").strip().lower()
            if cmd == "exit":
                break
            elif cmd == "add":
                value = input("Value: ")
                manager.add_item(value)
                print("Added.")
            elif cmd == "show":
                items = manager.show_items()
                for item in items:
                    print(f"Item: {item['id']} - {item['val']} at {item['date']}")
            elif cmd == "save":
                manager.save_items()
                print("Saved.")
            else:
                print("Unknown command.")
    else:
        print("Wrong!")

if __name__ == "__main__":
    main()

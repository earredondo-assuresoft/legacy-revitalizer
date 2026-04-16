# Refactored Item Manager (Legacy Revitalizer)

## Goal
Refactor a legacy, insecure, and unmaintainable Python script into a modular, testable, and secure codebase following SOLID, CLEAN, and KISS principles.

## Process & Decisions
- **Exploration:** Extracted and documented the original code and its intent.
- **Analysis:** Identified code smells, security risks, and design flaws.
- **Refactor:**
  - Split logic into `Authenticator` and `ItemManager` classes.
  - Removed global variables; encapsulated state.
  - Improved naming, modularity, and error handling.
  - Added type hints and docstrings.
  - CLI logic in `main.py`.
- **Testing:**
  - Created `test_authenticator.py` and `test_item_manager.py` using `unittest`.
  - All tests pass (happy path and edge cases).
- **Security & Review:**
  - Documented risks and best practices.
  - Provided recommendations for further hardening.

## How to Run the Code
From the `refactored/` folder:
```bash
python main.py
```

## How to Run the Tests
From the `refactored/` folder:
```bash
python test_authenticator.py
python test_item_manager.py
```

## Further Improvements
- Move credentials to environment/config file.
- Add password hashing and user management.
- Add input validation and logging.
- Integrate static analysis tools (e.g., Bandit).

---

For full documentation, see the `../docs/` folder.

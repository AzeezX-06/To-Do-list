## Quick-Calc — SWE Testing Assignment

Quick-Calc is a small, stateful calculator implemented in Python for the *Advanced Software Engineering* testing assignment.  
It supports the four basic operations (addition, subtraction, multiplication, and division), a clear operation, and a simple
command-line interface that simulates button presses.

The focus of this repository is not UI complexity, but **clean, testable design** and a **multi-layered test suite** that
demonstrates core software testing concepts.

---

### Project Structure

- `quick_calc/core.py`: Pure calculation functions (`add`, `subtract`, `multiply`, `divide`) and a small domain-specific
  exception type.
- `quick_calc/app.py`: `Calculator` class that models a button-driven calculator and wires user-style input to the core logic.
- `main.py`: Minimal command-line interface that lets you press "buttons" via text.
- `tests/`: Pytest-based unit and integration tests.
- `requirements.txt`: Python dependencies for running the tests.

---

### Prerequisites

- **Python**: 3.10 or newer recommended.
- **pip**: Python package manager.

You can optionally use a virtual environment to keep dependencies isolated.

---

### Setup Instructions

1. **Clone or download** the repository into a local directory.
2. (Optional but recommended) **Create and activate a virtual environment**:

   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # Windows (cmd)
   .venv\Scripts\activate.bat
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies** (currently only `pytest` for the test suite):

   ```bash
   pip install -r requirements.txt
   ```

---

### Running the Application

To start the simple command-line Quick-Calc interface, run:

```bash
python main.py
```

You can then type button-like commands, for example:

- `5 + 3 =` → should show `8`
- `10 / 4 =` → should show `2.5`
- `9 - 12 =` → should show `-3`
- `C` → clears the current state and resets the display to `0`

Type `q` to quit the program.

---

### How to Run Tests

All tests (unit and integration) are executed with a **single command** using `pytest` from the project root:

```bash
pytest
```

The test suite includes:

- **Unit tests** in `tests/test_unit_core.py` for the pure calculation functions.
- **Integration tests** in `tests/test_integration_app.py` that exercise the `Calculator` class and the
  `run_button_sequence` helper to simulate realistic button interactions (e.g., `"5 + 3 ="`, `"9 - 4 = C"`).

---

### Testing Framework Research: Pytest vs Unittest

For this Python project, two common choices for automated testing are **Pytest** and the built-in **Unittest** framework.
Unittest is part of Python’s standard library and follows an xUnit-style approach: tests are written as classes that inherit
from `unittest.TestCase`, and assertions are made using methods such as `self.assertEqual` or `self.assertRaises`.
This makes it familiar to anyone coming from JUnit or similar frameworks, and it has the advantage of **zero external
dependencies**. However, the class-based boilerplate can make small tests feel verbose, and some advanced features (such as
parameterized tests or powerful fixtures) either require additional packages or more manual setup.

Pytest, on the other hand, is an **external but lightweight** framework that focuses on readability and productivity.
Tests are typically just plain functions with simple `assert` statements, which keeps the code concise and easy to read.
Pytest includes powerful features out of the box: fixtures for managing reusable setup/teardown logic, excellent assertion
introspection (clear failure messages without extra effort), and straightforward support for parameterized tests and plugins.
The downside is the extra dependency and a learning curve around its fixture model. For this repository I chose **Pytest**
because its low ceremony and expressive assertions are a great fit for a compact project that emphasises testing concepts.
It reduces noise in the tests, which makes the intent of each test clearer and keeps the focus on behaviour rather than
framework mechanics.


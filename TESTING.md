## Testing Strategy for Quick-Calc

This project uses a **multi-layered testing strategy** to validate the Quick-Calc application. The core idea is to keep
the domain logic in small, testable units while also exercising the system through higher-level interactions that resemble
real user behaviour.

- **What is tested**
  - The pure calculation functions in `quick_calc/core.py` (`add`, `subtract`, `multiply`, `divide`) via **unit tests**.
  - Typical and edge-case arithmetic behaviour, including negative numbers, decimal results, and very large numbers.
  - The `Calculator` class in `quick_calc/app.py`, which simulates a button-driven calculator and orchestrates state
    transitions, via **integration tests**.
  - End-to-end interactions such as `"5 + 3 ="`, the effect of `"C"` (Clear), and recovery from division-by-zero errors.

- **What is not tested (and why)**
  - The low-level terminal I/O of the `main.py` command-line loop is not tested directly; instead, tests target the
    `Calculator` and `run_button_sequence` helper. This keeps tests focused on deterministic logic rather than console
    specifics.
  - Non-functional attributes such as performance under heavy load, memory usage, or usability studies are not covered,
    since the assignment emphasises correctness and testing concepts over production-grade non-functional requirements.

Overall, the strategy is to maximise confidence in the core logic and its integration with the “button input” layer while
keeping the test suite small, fast, and easy to understand.

---

### Relation to Lecture 3 Concepts

#### 1. Testing Pyramid

The test suite follows the spirit of the **Testing Pyramid** by having more unit tests than higher-level tests:

- **Unit tests** (base of the pyramid) live in `tests/test_unit_core.py` and focus on individual functions. There are
  multiple tests for each operation, including edge cases such as division by zero and large numbers.
- **Integration tests** (middle of the pyramid) live in `tests/test_integration_app.py` and are fewer in number. They
  verify that the `Calculator` correctly coordinates user-style input (button presses) with the pure calculation layer.

This keeps the base of the pyramid broad and inexpensive to run, while still providing a layer of higher-level tests to
catch issues in the way components interact.

#### 2. Black-Box vs White-Box Testing

- The **unit tests** for `quick_calc/core.py` are written in a mostly **white-box** manner. They know the exact functions
  exposed by the module and systematically cover different branches of behaviour (e.g., successful division vs. raising
  `CalculationError` on division by zero, large-number arithmetic).
- The **integration tests** for the `Calculator` behave more like **black-box** tests: they simulate user-visible button
  sequences (`"5 + 3 ="`, `"9 - 4 = C"`) and assert on the resulting display text without relying on the internal state
  representation. The tests effectively treat the calculator as a black box with a simple input/output interface.

This combination exercises both the internal implementation details (for precision and coverage) and the externally
observable behaviour (for user-facing correctness).

#### 3. Functional vs Non-Functional Testing

All tests in this repository are **functional tests**: they verify that the calculator produces the correct outputs for
given inputs and handles edge cases like division by zero gracefully. Non-functional aspects such as performance,
scalability, or usability are not addressed because the system is intentionally small and used for teaching functional
testing concepts. In a larger system, additional non-functional tests (e.g., performance benchmarks or stress tests)
would complement this functional suite.

#### 4. Regression Testing

Although this is a small project, the test suite can also serve as a **regression testing** safety net. If the arithmetic
logic or the `Calculator` interaction model is modified in future versions (e.g., adding new operations or memory
functions), rerunning the same tests with `pytest` will help detect unintended changes in behaviour. Any failing test
would signal a regression in previously working functionality, guiding the developer to either fix the bug or update the
test to reflect an intentional design change.

---

### Test Suite Summary

| Test Name                                      | Type         | Description                                                    | Status |
| --------------------------------------------- | ------------ | -------------------------------------------------------------- | ------ |
| `test_addition_of_two_positive_integers`      | Unit         | Verifies basic integer addition (5 + 3 = 8).                   | Pass   |
| `test_subtraction_with_resulting_positive_value` | Unit      | Verifies subtraction where the result is positive (10 − 4).    | Pass   |
| `test_subtraction_with_resulting_negative_value` | Unit      | Verifies subtraction that yields a negative result (3 − 5).    | Pass   |
| `test_multiplication_of_two_integers`         | Unit         | Verifies multiplication (6 × 7 = 42).                          | Pass   |
| `test_division_of_two_integers`               | Unit         | Verifies integer division (20 ÷ 5 = 4).                        | Pass   |
| `test_division_with_decimal_result`           | Unit         | Verifies division that yields a decimal (7 ÷ 2 = 3.5).         | Pass   |
| `test_division_by_zero_raises_calculation_error` | Unit      | Confirms division by zero raises a domain-specific exception.  | Pass   |
| `test_operations_with_large_numbers`          | Unit         | Checks behaviour with very large numbers.                      | Pass   |
| `test_full_addition_interaction_sequence`     | Integration  | Simulates `5 + 3 =` via button sequence and checks display.    | Pass   |
| `test_clear_resets_display_after_calculation` | Integration  | Verifies `C` clears the display after a calculation.           | Pass   |
| `test_decimal_calculation_via_button_sequence` | Integration | Simulates `7 / 2 =` and checks for `3.5` on the display.       | Pass   |
| `test_division_by_zero_shows_error_and_recovers_on_next_input` | Integration | Ensures division by zero shows `Error` and recovers on input. | Pass   |

> Note: The “Status” column assumes that `pytest` has been installed via `pip install -r requirements.txt` and the
> tests are run with `pytest` from the project root.


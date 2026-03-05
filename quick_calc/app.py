from __future__ import annotations

from .core import add, subtract, multiply, divide, CalculationError


class Calculator:
    """
    Simple stateful calculator that simulates button presses.

    It keeps track of the current display value, a stored value, and a pending
    operator. This is the "application layer" that wires user-style input
    (digits, operators, clear) to the pure calculation functions in core.py.
    """

    def __init__(self) -> None:
        self.clear()

    def clear(self) -> None:
        self._display = "0"
        self._stored_value: float | None = None
        self._pending_operator: str | None = None
        self._reset_on_next_digit = False
        self._error = False

    # Public API -----------------------------------------------------

    def press_digit(self, digit: str) -> None:
        if not digit.isdigit() or len(digit) != 1:
            raise ValueError(f"Invalid digit: {digit!r}")

        if self._error:
            # Start fresh after an error if the user presses a digit.
            self.clear()

        if self._reset_on_next_digit or self._display == "0":
            self._display = digit
            self._reset_on_next_digit = False
        else:
            self._display += digit

    def press_decimal_point(self) -> None:
        if self._error:
            self.clear()

        if self._reset_on_next_digit:
            self._display = "0."
            self._reset_on_next_digit = False
        elif "." not in self._display:
            self._display += "."

    def press_operator(self, operator: str) -> None:
        if operator not in {"+", "-", "*", "/"}:
            raise ValueError(f"Invalid operator: {operator!r}")

        if self._error:
            # Ignore operators while in error state until user clears.
            return

        if self._pending_operator is not None and not self._reset_on_next_digit:
            # Chain operations: apply any pending operator first.
            self._apply_pending_operator()

        try:
            self._stored_value = float(self._display)
        except ValueError:
            self._set_error()
            return

        self._pending_operator = operator
        self._reset_on_next_digit = True

    def press_equals(self) -> None:
        if self._error:
            return

        if self._pending_operator is None or self._stored_value is None:
            # Nothing to do.
            return

        self._apply_pending_operator()

    def press_clear(self) -> None:
        self.clear()

    def get_display(self) -> str:
        return self._display

    # Internal helpers -----------------------------------------------

    def _apply_pending_operator(self) -> None:
        try:
            current_value = float(self._display)
        except ValueError:
            self._set_error()
            return

        assert self._pending_operator is not None
        assert self._stored_value is not None

        try:
            if self._pending_operator == "+":
                result = add(self._stored_value, current_value)
            elif self._pending_operator == "-":
                result = subtract(self._stored_value, current_value)
            elif self._pending_operator == "*":
                result = multiply(self._stored_value, current_value)
            else:  # "/"
                result = divide(self._stored_value, current_value)
        except CalculationError:
            self._set_error()
            return

        self._display = self._format_result(result)
        self._stored_value = None
        self._pending_operator = None
        self._reset_on_next_digit = True

    def _set_error(self) -> None:
        self._display = "Error"
        self._stored_value = None
        self._pending_operator = None
        self._reset_on_next_digit = True
        self._error = True

    @staticmethod
    def _format_result(value: float) -> str:
        # Render integers without a decimal part, but keep decimals for
        # non-integers. Limit precision to avoid very long floats.
        if value.is_integer():
            return str(int(value))
        return f"{value:.10g}"


def run_button_sequence(sequence: list[str]) -> str:
    """
    Convenience helper used by integration tests.

    Simulates a user pressing a sequence of calculator buttons (digits,
    '.', '+', '-', '*', '/', '=', 'C') and returns the final display value.
    """
    calc = Calculator()
    for token in sequence:
        if token.isdigit():
            for ch in token:  # allow multi-digit tokens like "10"
                calc.press_digit(ch)
        elif token == ".":
            calc.press_decimal_point()
        elif token in {"+", "-", "*", "/"}:
            calc.press_operator(token)
        elif token == "=":
            calc.press_equals()
        elif token.upper() == "C":
            calc.press_clear()
        else:
            raise ValueError(f"Unsupported button in sequence: {token!r}")
    return calc.get_display()


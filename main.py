from __future__ import annotations

from quick_calc import Calculator


def main() -> None:
    """
    Very small command-line interface for Quick-Calc.

    This is intentionally simple: it lets the user type button-like commands
    (digits, operators, =, C) and shows the calculator display after each step.
    """
    print("Quick-Calc CLI")
    print("Type button presses separated by spaces, e.g.: 5 + 3 = ")
    print("Special commands: C (clear), q (quit)")

    calc = Calculator()
    while True:
        print(f"\nCurrent display: {calc.get_display()}")
        raw = input("Buttons> ").strip()
        if not raw:
            continue
        if raw.lower() in {"q", "quit", "exit"}:
            break

        for token in raw.split():
            if token.isdigit():
                for ch in token:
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
                print(f"Ignoring unknown button: {token!r}")


if __name__ == "__main__":
    main()


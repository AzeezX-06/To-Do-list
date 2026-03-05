from quick_calc.app import Calculator, run_button_sequence


def test_full_addition_interaction_sequence():
    # Simulate: 5 + 3 =  -> should show 8
    result = run_button_sequence(["5", "+", "3", "="])
    assert result == "8"


def test_clear_resets_display_after_calculation():
    # Simulate: 9 - 4 = C  -> display should be 0
    result = run_button_sequence(["9", "-", "4", "=", "C"])
    assert result == "0"


def test_decimal_calculation_via_button_sequence():
    # Simulate: 7 / 2 =  -> should show 3.5
    result = run_button_sequence(["7", "/", "2", "="])
    assert result == "3.5"


def test_division_by_zero_shows_error_and_recovers_on_next_input():
    calc = Calculator()
    calc.press_digit("5")
    calc.press_operator("/")
    calc.press_digit("0")
    calc.press_equals()
    assert calc.get_display() == "Error"

    # After error, pressing a digit should start fresh.
    calc.press_digit("9")
    assert calc.get_display() == "9"


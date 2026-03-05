from quick_calc.core import add, subtract, multiply, divide, CalculationError


def test_addition_of_two_positive_integers():
    assert add(5, 3) == 8


def test_subtraction_with_resulting_positive_value():
    assert subtract(10, 4) == 6


def test_subtraction_with_resulting_negative_value():
    assert subtract(3, 5) == -2


def test_multiplication_of_two_integers():
    assert multiply(6, 7) == 42


def test_division_of_two_integers():
    assert divide(20, 5) == 4


def test_division_with_decimal_result():
    result = divide(7, 2)
    assert result == 3.5


def test_division_by_zero_raises_calculation_error():
    try:
        divide(1, 0)
        raised = False
    except CalculationError:
        raised = True
    assert raised is True


def test_operations_with_large_numbers():
    large = 10**10
    assert add(large, large) == 2 * large


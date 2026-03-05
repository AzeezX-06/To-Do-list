from __future__ import annotations


class CalculationError(Exception):
    """Domain-specific error for invalid calculator operations."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise CalculationError("Division by zero is not allowed.")
    return a / b


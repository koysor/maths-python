import math
import pytest
import sympy
from maths_lib.calculus import power_rule, numerical_derivative


def test_power_rule():
    """Verify power_rule returns correct symbolic derivatives for various exponents."""
    assert power_rule("x", 2) == 2 * sympy.symbols("x")
    assert power_rule("y", 3) == 3 * sympy.symbols("y") ** 2
    assert power_rule("z", 0) == 0


def test_power_rule_handles_single_symbol_with_spaces_and_rejects_blank():
    """Verify power_rule treats variable as a single Symbol and rejects empty names."""
    assert power_rule("x y", 2) == 2 * sympy.Symbol("x y")
    with pytest.raises(ValueError, match="non-empty"):
        power_rule("  ", 2)


def test_numerical_derivative():
    """Verify numerical_derivative approximates derivatives using central differences."""
    # Derivative of x^2 at x=3 should be 6
    assert math.isclose(numerical_derivative(lambda x: x**2, 3), 6, rel_tol=1e-5)

    # Derivative of a constant should be 0
    assert math.isclose(numerical_derivative(lambda x: 5, 10), 0, abs_tol=1e-10)

    # Derivative of sin(x) at x=0 should be cos(0) = 1
    assert math.isclose(numerical_derivative(math.sin, 0), 1, rel_tol=1e-5)


@pytest.mark.parametrize("h", [0.0, -1e-5, math.nan, math.inf])
def test_numerical_derivative_rejects_invalid_step_size(h):
    """Verify non-positive or non-finite step sizes raise ValueError."""
    with pytest.raises(ValueError, match="positive finite"):
        numerical_derivative(lambda x: x**2, 1.0, h=h)

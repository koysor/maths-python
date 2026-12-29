"""Tests for page behaviour that only shows once a widget value changes."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

PAGES = Path(__file__).resolve().parent.parent / "app" / "pages"


def open_page(name: str) -> AppTest:
    """Run a page with its default widget values."""
    return AppTest.from_file(str(PAGES / name), default_timeout=120).run()


@pytest.mark.filterwarnings("error::RuntimeWarning")
def test_logarithm_base_one_draws_no_curve() -> None:
    page = open_page("862_algebra_logarithms.py")

    page.slider(key="log_base").set_value(1.0).run()

    assert not page.exception


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("101_differentiation_power_rule.py", "x^{12}"),
        ("binomial_expansion.py", "(a + b)^{12}"),
    ],
)
def test_two_digit_exponent_is_grouped_in_latex(name: str, expected: str) -> None:
    page = open_page(name)

    page.number_input[0].set_value(12).run()

    assert any(expected in element.value for element in page.markdown)


import pytest
from utils import add_numbers, is_even, reverse_string

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (-1, 1, 0),
    (0, 0, 0),
    (2.5, 3.5, 6.0),
])
def test_add_numbers(a, b, expected):
    assert add_numbers(a, b) == expected


@pytest.mark.parametrize("n,expected", [
    (2, True),
    (4, True),
    (1, False),
    (0, True),
    (-3, False),
])
def test_is_even(n, expected):
    assert is_even(n) == expected


@pytest.mark.parametrize("s,expected", [
    ("abc", "cba"),
    ("", ""),
    ("a", "a"),
    ("12345", "54321"),
])
def test_reverse_string(s, expected):
    assert reverse_string(s) == expected
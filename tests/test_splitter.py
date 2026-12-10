from decimal import Decimal

import pytest

from splitter import per_person

D = Decimal


def test_even_split_with_default_tip():
    assert per_person(100, 4) == D("28.75")


def test_uneven_split_rounds_up():
    # 100 / 3 = 33.333..., rounded up so the bill is covered
    assert per_person(100, 3, 0) == D("33.34")


def test_twenty_percent_tip():
    # 59.99 x 1.20 = 71.988, / 2 = 35.994, rounded up
    assert per_person(59.99, 2, 20) == D("36.00")


def test_zero_people_raises():
    with pytest.raises(ValueError):
        per_person(50, 0)


def test_negative_tip_raises():
    with pytest.raises(ValueError):
        per_person(50, 2, -5)
def test_single person():
    # 42.50 x 1.10 = 46.75
    assert per_person(42.50, 1, 10) == D("46.75)

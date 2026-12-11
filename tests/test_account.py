import pytest
from account import withdraw


def test_withdraw_basic():
    assert withdraw(1000, 200) == 798.0


def test_withdraw_all_with_fee():
    assert withdraw(101.0, 100.0) == 0.0


def test_withdraw_exceeds_balance():
    with pytest.raises(ValueError):
        withdraw(200, 200)


def test_withdraw_negative_amount():
    with pytest.raises(ValueError):
        withdraw(1000, -50)


def test_withdraw_zero_amount():
    with pytest.raises(ValueError):
        withdraw(1000, 0)


def test_withdraw_fractional():
    assert withdraw(500.55, 100.25) == 399.3

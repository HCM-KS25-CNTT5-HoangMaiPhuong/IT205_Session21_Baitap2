import pytest

from pos_logic import (
    calculate_total,
    add_to_order,
    InvalidQuantityError
)


def test_calculate_total():
    mock_order = [
        {
            "code": "P1",
            "quantity": 2
        },
        {
            "code": "F1",
            "quantity": 1
        }
    ]

    assert calculate_total(mock_order) == 125000


def test_invalid_quantity():
    with pytest.raises(InvalidQuantityError):
        add_to_order(
            drink_code="P1",
            quantity=-1,
            order_list=[]
        )
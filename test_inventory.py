import pytest
from inventory import process_sales


@pytest.mark.parametrize(
    "stock, orders, expected",
    [
        (100, [20], 80),
        (100, [0], 100),
        (100, [-5], 100),
        (100, [120], 100),
        (100, [100], 0),
        (100, [], 100),
        (100, [20, 0, -5, 90, 30], 50),
    ],
    ids=[
        "valid_sale",
        "zero_quantity",
        "negative_quantity",
        "insufficient_stock",
        "exact_stock",
        "empty_orders",
        "multiple_orders",
    ],
)
def test_process_sales(stock, orders, expected):
    assert process_sales(stock, orders) == expected
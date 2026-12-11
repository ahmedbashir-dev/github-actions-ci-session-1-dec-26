from checkout import checkout_total


def test_checkout_total():
    unit_price = 1999
    quantity = 2
    expected_total = 3998

    actual_total = checkout_total(unit_price, quantity)

    assert actual_total == expected_total

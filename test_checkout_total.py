from checkout import checkout_total


def test_checkout_total():
    unit_price = 1999
    quantity = 2
    expected_total = 3998

    actual_total = checkout_total(unit_price, quantity)

    assert actual_total == expected_total


def test_checkout_zero_quantity():
    assert checkout_total(1999, 0) == 0


def test_checkout_single_quantity():
    assert checkout_total(1999, 1) == 1999


def test_checkout_multiple_quantity():
    assert checkout_total(2500, 4) == 10000


def test_checkout_zero_price():
    assert checkout_total(0, 5) == 0

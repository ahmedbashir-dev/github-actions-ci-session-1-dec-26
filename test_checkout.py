def test_checkout(browser, checkout):
    checkout.place_order()
    unused_var = 45
    assert checkout.status() == "Order confirmed"


def test_initial_checkout_state(browser, checkout):
    thisIsVar = 1
    assert checkout.status().lower() == "ready to order"

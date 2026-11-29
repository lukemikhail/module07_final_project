
# tools.py
# Author: Luke Mikhail

from database import (
    add_change_request,
    find_order,
    find_product,
)


def look_up_order(db_file, order_id):
    """Look up an order using its order ID."""
    if not isinstance(order_id, str) or not order_id.strip():
        return "Please provide a valid order ID."

    order = find_order(db_file, order_id.strip().upper())

    if order is None:
        return f"I couldn't find order {order_id}."

    return (
        f"Order {order['order_id']} is for {order['item']}. "
        f"Status: {order['status']}. "
        f"Shipping address: {order['address']}."
    )


def check_stock(db_file, name):
    """Check the price and stock of a product."""
    if not isinstance(name, str) or not name.strip():
        return "Please provide a valid product name."

    product = find_product(db_file, name.strip().lower())

    if product is None:
        return f"I couldn't find {name} in our product list."

    if product["stock"] == 0:
        availability = "Currently out of stock."
    else:
        availability = f"{product['stock']} in stock."

    return (
        f"{product['name']}: ${product['price']:.2f}. "
        f"{availability}"
    )


def request_address_change(db_file, order_id, new_address):
    """File an address change request for staff approval."""
    if not isinstance(order_id, str) or not order_id.strip():
        return "Please provide your order ID."

    if not isinstance(new_address, str) or not new_address.strip():
        return "Please provide your new shipping address."

    order_id = order_id.strip().upper()
    new_address = new_address.strip()

    order = find_order(db_file, order_id)

    if order is None:
        return f"I couldn't find order {order_id}. No request was filed."

    number = add_change_request(db_file, order_id, new_address)

    return (
        f"Your address change request #{number} has been submitted. "
        "Staff must approve it before your shipping address is changed."
    )

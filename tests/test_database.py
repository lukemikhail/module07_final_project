
import os
import tempfile

import pytest

from database import (
    add_change_request,
    all_orders,
    approve_request,
    create_tables,
    find_order,
    find_product,
    find_request,
    reject_request,
    restock,
    status_report,
    waiting_requests,
)


@pytest.fixture
def db_file():
    with tempfile.TemporaryDirectory() as folder:
        db_path = os.path.join(folder, "test.db")
        create_tables(db_path)
        yield db_path


def test_find_order(db_file):
    order = find_order(db_file, "C100")
    assert order["customer"] == "Alex Morgan"
    assert order["status"] == "shipped"


def test_missing_order(db_file):
    assert find_order(db_file, "C999") is None


def test_find_product(db_file):
    product = find_product(db_file, "camping tent")
    assert product["price"] == 129.99
    assert product["stock"] == 8



def test_missing_product(db_file):
    assert find_product(db_file, "kayak") is None


def test_all_orders(db_file):
    orders = all_orders(db_file)
    assert len(orders) == 5


def test_add_change_request(db_file):
    number = add_change_request(db_file, "C101", "25 Palm Avenue, Tampa")
    request = find_request(db_file, number)
    assert request["order_id"] == "C101"
    assert request["status"] == "waiting"


def test_waiting_requests(db_file):
    add_change_request(db_file, "C101", "New address")
    assert len(waiting_requests(db_file)) == 1


def test_approve_request(db_file):
    number = add_change_request(db_file, "C101", "New address")
    result = approve_request(db_file, number)

    assert "approved" in result
    assert find_order(db_file, "C101")["address"] == "New address"
    assert find_request(db_file, number)["status"] == "approved"


def test_reject_request(db_file):
    number = add_change_request(db_file, "C101", "New address")
    result = reject_request(db_file, number)

    assert "rejected" in result
    assert find_order(db_file, "C101")["address"] == "25 Palm Avenue"
    assert find_request(db_file, number)["status"] == "rejected"


def test_cannot_approve_rejected_request(db_file):
    number = add_change_request(db_file, "C101", "New address")
    reject_request(db_file, number)

    result = approve_request(db_file, number)

    assert "rejected" in result
    assert find_order(db_file, "C101")["address"] == "25 Palm Avenue"


def test_status_report_counts_orders(db_file):
    report = status_report(db_file)
    assert report == [
        {"status": "delivered", "orders": 1},
        {"status": "processing", "orders": 2},
        {"status": "shipped", "orders": 2},
    ]


def test_restock(db_file):
    restock(db_file, "camping tent", 15)
    assert find_product(db_file, "camping tent")["stock"] == 15


def test_restock_leaves_other_products_unchanged(db_file):
    restock(db_file, "camping tent", 15)
    assert find_product(db_file, "hiking backpack")["stock"] == 12

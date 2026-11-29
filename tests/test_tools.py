
import os
import tempfile

import pytest

from database import create_tables, query_all
from tools import (
    check_stock,
    look_up_order,
    request_address_change,
)


@pytest.fixture
def db_file():
    with tempfile.TemporaryDirectory() as folder:
        db_path = os.path.join(folder, "test.db")
        create_tables(db_path)
        yield db_path


def test_look_up_order(db_file):
    result = look_up_order(db_file, "C100")
    assert "shipped" in result
    assert "camping tent" in result


def test_look_up_order_invalid(db_file):
    result = look_up_order(db_file, "")
    assert "valid order ID" in result


def test_check_stock(db_file):
    result = check_stock(db_file, "camping tent")
    assert "$129.99" in result
    assert "8 in stock" in result


def test_check_stock_out_of_stock(db_file):
    result = check_stock(db_file, "hiking boots")
    assert "out of stock" in result


def test_check_stock_missing_product(db_file):
    result = check_stock(db_file, "kayak")
    assert "couldn't find" in result


def test_request_address_change(db_file):
    result = request_address_change(
        db_file, "C101", "25 Palm Avenue, Tampa"
    )
    assert "submitted" in result
    assert "approve" in result.lower()

    requests = query_all(db_file, "SELECT * FROM change_requests")
    assert len(requests) == 1


def test_address_change_without_order_id(db_file):
    result = request_address_change(
        db_file, "", "25 Palm Avenue, Tampa"
    )
    assert "order ID" in result

    requests = query_all(db_file, "SELECT * FROM change_requests")
    assert len(requests) == 0


def test_address_change_unknown_order(db_file):
    result = request_address_change(
        db_file, "C999", "25 Palm Avenue, Tampa"
    )
    assert "No request was filed" in result

    requests = query_all(db_file, "SELECT * FROM change_requests")
    assert len(requests) == 0

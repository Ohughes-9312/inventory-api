import pytest


def create_test_product(client, starting_stock=50):
    """Create a category and product for transaction tests."""

    category_response = client.post(
        "/categories/",
        json={
            "category_name": "Transaction Test Category",
            "description": "Category for inventory transaction tests",
        },
    )
    assert category_response.status_code == 201
    category_id = category_response.json()["category_id"]

    product_response = client.post(
        "/products/",
        json={
            "product_name": "Transaction Test Product",
            "sku": "TRANS-1001",
            "description": "Product for transaction testing",
            "category_id": category_id,
            "unit_price": "29.99",
            "quantity_in_stock": starting_stock,
            "reorder_level": 10,
        },
    )
    assert product_response.status_code == 201, product_response.text

    return product_response.json()["product_id"]


def get_product_stock(client, product_id):
    """Retrieve the current stock quantity for a product."""

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200

    return response.json()["quantity_in_stock"]


def create_transaction(client, product_id, transaction_type, quantity):
    """Submit an inventory transaction."""

    return client.post(
        "/transactions/",
        json={
            "product_id": product_id,
            "transaction_type": transaction_type,
            "quantity": quantity,
            "notes": "Automated transaction test",
        },
    )


# --------------------------------------------------
# STOCK IN
# --------------------------------------------------

def test_stock_in_increases_inventory(client):
    product_id = create_test_product(client, starting_stock=50)

    response = create_transaction(
        client, product_id, "STOCK_IN", 20
    )

    assert response.status_code == 201
    assert get_product_stock(client, product_id) == 70


# --------------------------------------------------
# STOCK OUT
# --------------------------------------------------

def test_stock_out_decreases_inventory(client):
    product_id = create_test_product(client, starting_stock=50)

    response = create_transaction(
        client, product_id, "STOCK_OUT", 15
    )

    assert response.status_code == 201
    assert get_product_stock(client, product_id) == 35


# --------------------------------------------------
# INVENTORY ADJUSTMENTS
# --------------------------------------------------

def test_adjustment_in_increases_inventory(client):
    product_id = create_test_product(client, starting_stock=50)

    response = create_transaction(
        client, product_id, "ADJUSTMENT_IN", 5
    )

    assert response.status_code == 201
    assert get_product_stock(client, product_id) == 55


def test_adjustment_out_decreases_inventory(client):
    product_id = create_test_product(client, starting_stock=50)

    response = create_transaction(
        client, product_id, "ADJUSTMENT_OUT", 5
    )

    assert response.status_code == 201
    assert get_product_stock(client, product_id) == 45


# --------------------------------------------------
# INVENTORY VALIDATION
# --------------------------------------------------

def test_stock_out_rejects_insufficient_inventory(client):
    product_id = create_test_product(client, starting_stock=10)

    response = create_transaction(
        client, product_id, "STOCK_OUT", 20
    )

    assert response.status_code == 409

    # Stock must remain unchanged.
    assert get_product_stock(client, product_id) == 10


def test_failed_transaction_is_not_recorded(client):
    product_id = create_test_product(client, starting_stock=5)

    response = create_transaction(
        client, product_id, "STOCK_OUT", 10
    )

    assert response.status_code == 409

    history_response = client.get("/transactions/")

    assert history_response.status_code == 200
    assert len(history_response.json()) == 0


def test_transaction_rejects_invalid_product(client):
    response = create_transaction(
        client, 99999, "STOCK_IN", 10
    )

    assert response.status_code == 404


def test_transaction_rejects_invalid_type(client):
    product_id = create_test_product(client)

    response = create_transaction(
        client, product_id, "INVALID_TYPE", 10
    )

    assert response.status_code == 422
    assert get_product_stock(client, product_id) == 50


def test_transaction_rejects_zero_quantity(client):
    product_id = create_test_product(client)

    response = create_transaction(
        client, product_id, "STOCK_IN", 0
    )

    assert response.status_code == 422
    assert get_product_stock(client, product_id) == 50


# --------------------------------------------------
# TRANSACTION HISTORY
# --------------------------------------------------

def test_get_transaction_history(client):
    product_id = create_test_product(client)

    first_transaction = create_transaction(
        client, product_id, "STOCK_IN", 10
    )
    second_transaction = create_transaction(
        client, product_id, "STOCK_OUT", 5
    )

    assert first_transaction.status_code == 201
    assert second_transaction.status_code == 201

    response = client.get("/transactions/")

    assert response.status_code == 200

    transactions = response.json()

    assert len(transactions) == 2


def test_get_individual_transaction(client):
    product_id = create_test_product(client)

    create_response = create_transaction(
        client, product_id, "STOCK_IN", 10
    )

    assert create_response.status_code == 201

    transaction_id = create_response.json()["transaction_id"]

    response = client.get(
        f"/transactions/{transaction_id}"
    )

    assert response.status_code == 200
    assert response.json()["transaction_id"] == transaction_id
    assert response.json()["transaction_type"] == "STOCK_IN"
    assert response.json()["quantity"] == 10


def test_get_nonexistent_transaction(client):
    response = client.get("/transactions/99999")

    assert response.status_code == 404


# --------------------------------------------------
# PRODUCT DELETION PROTECTION
# --------------------------------------------------

def test_cannot_delete_product_with_transaction_history(client):
    product_id = create_test_product(client)

    transaction_response = create_transaction(
        client, product_id, "STOCK_IN", 10
    )

    assert transaction_response.status_code == 201

    delete_response = client.delete(
        f"/products/{product_id}"
    )

    assert delete_response.status_code == 409

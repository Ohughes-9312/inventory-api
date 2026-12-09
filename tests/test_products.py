
def create_test_category(client):
    response = client.post(
        "/categories/",
        json={
            "category_name": "Test Electronics",
            "description": "Electronics for automated testing",
        },
    )

    if response.status_code == 409:
        existing = client.get("/categories/")
        for category in existing.json():
            if category["category_name"] == "Test Electronics":
                return category["category_id"]

    assert response.status_code == 201
    return response.json()["category_id"]


def create_test_supplier(client):
    response = client.post(
        "/suppliers/",
        json={
            "supplier_name": "Test Electronics Supplier",
            "email": "electronics@testsupplier.com",
            "phone": "555-0150",
        },
    )

    if response.status_code == 409:
        existing = client.get("/suppliers/")
        for supplier in existing.json():
            if supplier["email"] == "electronics@testsupplier.com":
                return supplier["supplier_id"]

    assert response.status_code == 201
    return response.json()["supplier_id"]


def create_test_product(client, sku="TEST-1001"):
    category_id = create_test_category(client)
    supplier_id = create_test_supplier(client)

    response = client.post(
        "/products/",
        json={
            "category_id": category_id,
            "supplier_id": supplier_id,
            "sku": sku,
            "product_name": "Test Wireless Keyboard",
            "description": "Wireless keyboard for automated testing",
            "unit_price": 29.99,
            "quantity_in_stock": 50,
            "reorder_level": 10,
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_product(client):
    product = create_test_product(client)

    assert product["sku"] == "TEST-1001"
    assert product["product_name"] == "Test Wireless Keyboard"
    assert product["unit_price"] == "29.99"
    assert product["quantity_in_stock"] == 50
    assert product["reorder_level"] == 10
    assert "product_id" in product


def test_get_product(client):
    product = create_test_product(client)

    response = client.get(f"/products/{product['product_id']}")

    assert response.status_code == 200
    assert response.json()["product_id"] == product["product_id"]
    assert response.json()["sku"] == "TEST-1001"


def test_get_nonexistent_product(client):
    response = client.get("/products/99999")

    assert response.status_code == 404


def test_get_products(client):
    create_test_product(client, sku="TEST-1001")
    create_test_product(client, sku="TEST-1002")

    response = client.get("/products/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_product(client):
    product = create_test_product(client)

    response = client.put(
        f"/products/{product['product_id']}",
        json={
            "product_name": "Updated Wireless Keyboard",
            "unit_price": 34.99,
            "quantity_in_stock": 45,
        },
    )

    assert response.status_code == 200

    updated_product = response.json()

    assert updated_product["product_name"] == "Updated Wireless Keyboard"
    assert updated_product["unit_price"] == "34.99"
    assert updated_product["quantity_in_stock"] == 45
    assert updated_product["sku"] == "TEST-1001"
    assert updated_product["reorder_level"] == 10


def test_update_nonexistent_product(client):
    response = client.put(
        "/products/99999",
        json={"product_name": "Missing Product"},
    )

    assert response.status_code == 404


def test_create_product_with_duplicate_sku(client):
    create_test_product(client, sku="DUPLICATE-1001")

    category_id = create_test_category(client)
    supplier_id = create_test_supplier(client)

    response = client.post(
        "/products/",
        json={
            "category_id": category_id,
            "supplier_id": supplier_id,
            "sku": "DUPLICATE-1001",
            "product_name": "Another Keyboard",
            "description": "Duplicate SKU test",
            "unit_price": 25.00,
            "quantity_in_stock": 20,
            "reorder_level": 5,
        },
    )

    assert response.status_code == 409


def test_create_product_with_invalid_category(client):
    supplier_id = create_test_supplier(client)

    response = client.post(
        "/products/",
        json={
            "category_id": 99999,
            "supplier_id": supplier_id,
            "sku": "TEST-INVALID-CAT",
            "product_name": "Invalid Category Product",
            "unit_price": 19.99,
            "quantity_in_stock": 10,
            "reorder_level": 2,
        },
    )

    assert response.status_code == 400


def test_create_product_with_invalid_supplier(client):
    category_id = create_test_category(client)

    response = client.post(
        "/products/",
        json={
            "category_id": category_id,
            "supplier_id": 99999,
            "sku": "TEST-INVALID-SUP",
            "product_name": "Invalid Supplier Product",
            "unit_price": 19.99,
            "quantity_in_stock": 10,
            "reorder_level": 2,
        },
    )

    assert response.status_code == 400


def test_delete_product(client):
    product = create_test_product(client)

    response = client.delete(
        f"/products/{product['product_id']}"
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/products/{product['product_id']}"
    )

    assert get_response.status_code == 404


def test_delete_nonexistent_product(client):
    response = client.delete("/products/99999")

    assert response.status_code == 404

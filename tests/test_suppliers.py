def test_create_supplier(client):
    response = client.post(
        "/suppliers/",
        json={
            "supplier_name": "Test Supply Company",
            "email": "test@supplycompany.com",
            "phone": "555-0100",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["supplier_name"] == "Test Supply Company"
    assert data["email"] == "test@supplycompany.com"
    assert data["phone"] == "555-0100"
    assert "supplier_id" in data

def test_create_supplier_rejects_invalid_email(client):
    response = client.post(
        "/suppliers/",
        json={
            "supplier_name": "Invalid Email Supplier",
            "email": "not-an-email",
            "phone": "555-0100",
        },
    )

    assert response.status_code == 422

def test_get_supplier(client):
    create_response = client.post(
        "/suppliers/",
        json={
            "supplier_name": "Office Supply Co",
            "email": "office@supplyco.com",
            "phone": "555-0120",
        },
    )

    supplier_id = create_response.json()["supplier_id"]

    response = client.get(f"/suppliers/{supplier_id}")

    assert response.status_code == 200
    assert response.json()["supplier_name"] == "Office Supply Co"
    assert response.json()["email"] == "office@supplyco.com"
    assert response.json()["supplier_id"] == supplier_id

def test_get_nonexistent_supplier(client):
    response = client.get("/suppliers/99999")

    assert response.status_code == 404


def test_update_supplier(client):
    create_response = client.post(
        "/suppliers/",
        json={
            "supplier_name": "Original Supplier",
            "email": "original@supplier.com",
            "phone": "555-0130",
        },
    )

    supplier_id = create_response.json()["supplier_id"]

    response = client.put(
        f"/suppliers/{supplier_id}",
        json={
            "supplier_name": "Updated Supplier",
            "phone": "555-0199",
        },
    )

    assert response.status_code == 200
    assert response.json()["supplier_name"] == "Updated Supplier"
    assert response.json()["phone"] == "555-0199"
    assert response.json()["email"] == "original@supplier.com"


def test_delete_supplier(client):
    create_response = client.post(
        "/suppliers/",
        json={
            "supplier_name": "Temporary Supplier",
            "email": "temporary@supplier.com",
            "phone": "555-0140",
        },
    )

    supplier_id = create_response.json()["supplier_id"]

    response = client.delete(f"/suppliers/{supplier_id}")

    assert response.status_code == 204

    get_response = client.get(f"/suppliers/{supplier_id}")

    assert get_response.status_code == 404

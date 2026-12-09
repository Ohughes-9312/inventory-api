def test_create_category(client):
    response = client.post(
        "/categories",
        json={
            "category_name": "Test Electronics",
            "description": "Automated test category",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["category_name"] == "Test Electronics"
    assert data["description"] == "Automated test category"
    assert "category_id" in data

def test_create_category_rejects_empty_name(client):
    response = client.post(
        "/categories/",
        json={
            "category_name": "   ",
            "description": "This should be rejected",
        },
    )

    assert response.status_code == 422

def test_get_category(client):
    create_response = client.post(
        "/categories/",
        json={
            "category_name": "Office Supplies",
            "description": "Office equipment and supplies",
        },
    )

    category_id = create_response.json()["category_id"]

    response = client.get(f"/categories/{category_id}")

    assert response.status_code == 200
    assert response.json()["category_name"] == "Office Supplies"
    assert response.json()["category_id"] == category_id

def test_get_nonexistent_category(client):
    response = client.get("/categories/99999")

    assert response.status_code == 404

def test_update_category(client):
    create_response = client.post(
        "/categories/",
        json={
            "category_name": "Computer Accessories",
            "description": "Original description",
        },
    )

    category_id = create_response.json()["category_id"]

    response = client.put(
        f"/categories/{category_id}",
        json={
            "category_name": "Computer Equipment",
            "description": "Updated category description",
        },

    )

    assert response.status_code == 200
    assert response.json()["category_name"] == "Computer Equipment"
    assert response.json()["description"] == "Updated category description"

def test_delete_category(client):
    create_response = client.post(
        "/categories",
        json={
            "category_name": "Temporary Category",
            "description": "Category created for deletion testing",
        },
    )

    category_id = create_response.json()["category_id"]

    response = client.delete(f"/categories/{category_id}")

    assert response.status_code == 204

    # Confirm the category no longer exists.
    get_response = client.get(f"/categories/{category_id}")

    assert get_response.status_code == 404
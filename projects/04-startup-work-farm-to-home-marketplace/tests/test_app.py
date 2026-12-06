import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import app as marketplace


def make_client(monkeypatch, tmp_path):
    monkeypatch.setattr(marketplace, "DATABASE_PATH", tmp_path / "marketplace.sqlite3")
    marketplace.initialize_database()
    return TestClient(marketplace.app)


def test_checkout_reserves_inventory_and_calculates_delivery(monkeypatch, tmp_path):
    with make_client(monkeypatch, tmp_path) as client:
        product = client.get("/api/products").json()[0]
        starting_quantity = product["quantity"]

        response = client.post(
            "/api/orders",
            json={
                "customer_name": "Test Consumer",
                "area": "North Valley",
                "fulfillment": "delivery",
                "items": [{"product_id": product["id"], "quantity": 1}],
            },
        )

        assert response.status_code == 201
        order = response.json()
        assert order["status"] == "placed"
        assert order["payment_status"] == "simulated_paid"
        assert order["delivery_fee"] == 35
        assert order["total"] == order["subtotal"] + 35
        updated_product = next(
            item for item in client.get("/api/products").json() if item["id"] == product["id"]
        )
        assert updated_product["quantity"] == starting_quantity - 1


def test_checkout_rejects_unavailable_stock_without_creating_order(monkeypatch, tmp_path):
    with make_client(monkeypatch, tmp_path) as client:
        product = client.get("/api/products").json()[0]
        response = client.post(
            "/api/orders",
            json={
                "customer_name": "Test Consumer",
                "area": "North Valley",
                "fulfillment": "pickup",
                "items": [{"product_id": product["id"], "quantity": product["quantity"] + 1}],
            },
        )

        assert response.status_code == 409
        assert client.get("/api/orders").json() == []


def test_checkout_keeps_farm_fulfillment_separate(monkeypatch, tmp_path):
    with make_client(monkeypatch, tmp_path) as client:
        products = client.get("/api/products").json()
        response = client.post(
            "/api/orders",
            json={
                "customer_name": "Test Consumer",
                "area": "North Valley",
                "fulfillment": "pickup",
                "items": [
                    {"product_id": products[0]["id"], "quantity": 1},
                    {"product_id": products[3]["id"], "quantity": 1},
                ],
            },
        )

        assert response.status_code == 400
        assert client.get("/api/orders").json() == []


def test_farmer_approval_listing_and_cancellation_restore_stock(monkeypatch, tmp_path):
    with make_client(monkeypatch, tmp_path) as client:
        application = client.post(
            "/api/farmers",
            json={
                "name": "Test Grower",
                "farm_name": "Little Field Farm",
                "area": "North Valley",
                "phone": "9000012345",
            },
        )
        farmer_id = application.json()["id"]
        listing = {
            "farmer_id": farmer_id,
            "name": "Fresh okra",
            "category": "Vegetables",
            "unit": "500 g",
            "price": 60,
            "quantity": 8,
            "harvest_note": "Picked today",
        }
        assert client.post("/api/products", json=listing).status_code == 400
        assert client.patch(f"/api/farmers/{farmer_id}/approve").status_code == 200
        product = client.post("/api/products", json=listing).json()

        order = client.post(
            "/api/orders",
            json={
                "customer_name": "Test Consumer",
                "area": "North Valley",
                "fulfillment": "pickup",
                "items": [{"product_id": product["id"], "quantity": 2}],
            },
        ).json()
        assert client.patch(
            f"/api/orders/{order['id']}/status", json={"status": "delivered"}
        ).status_code == 409
        client.patch(f"/api/orders/{order['id']}/status", json={"status": "accepted"})
        client.patch(f"/api/orders/{order['id']}/status", json={"status": "packing"})
        cancelled = client.patch(
            f"/api/orders/{order['id']}/status", json={"status": "cancelled"}
        ).json()

        assert cancelled["payment_status"] == "simulated_refund"
        assert cancelled["status"] == "cancelled"
        updated_product = next(
            item for item in client.get("/api/products").json() if item["id"] == product["id"]
        )
        assert updated_product["quantity"] == 8

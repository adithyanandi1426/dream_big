from __future__ import annotations

import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field


PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
DATABASE_PATH = Path(os.getenv("FARM_TO_HOME_DB", DATA_DIR / "farm_to_home.sqlite3"))
STATIC_DIR = PROJECT_DIR / "static"
STATIC_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Farm to Home", version="0.1.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class CartLine(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=50)


class CheckoutRequest(BaseModel):
    customer_name: str = Field(min_length=2, max_length=80)
    area: str = Field(min_length=2, max_length=100)
    fulfillment: Literal["delivery", "pickup"]
    items: list[CartLine] = Field(min_length=1)


class FarmerRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    farm_name: str = Field(min_length=2, max_length=100)
    area: str = Field(min_length=2, max_length=100)
    phone: str = Field(min_length=8, max_length=25)


class ProductRequest(BaseModel):
    farmer_id: int
    name: str = Field(min_length=2, max_length=80)
    category: str = Field(min_length=2, max_length=40)
    unit: str = Field(min_length=1, max_length=30)
    price: int = Field(gt=0, le=100000)
    quantity: int = Field(gt=0, le=10000)
    harvest_note: str = Field(min_length=2, max_length=100)


class OrderStatusRequest(BaseModel):
    status: Literal[
        "accepted",
        "packing",
        "ready",
        "out_for_delivery",
        "delivered",
        "cancelled",
    ]


def connect() -> sqlite3.Connection:
    DATA_DIR.mkdir(exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH, timeout=10, isolation_level=None)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database() -> None:
    with closing(connect()) as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS farmers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                farm_name TEXT NOT NULL,
                area TEXT NOT NULL,
                phone TEXT NOT NULL,
                approved INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farmer_id INTEGER NOT NULL REFERENCES farmers(id),
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                unit TEXT NOT NULL,
                price INTEGER NOT NULL CHECK(price > 0),
                quantity INTEGER NOT NULL CHECK(quantity >= 0),
                harvest_note TEXT NOT NULL,
                active INTEGER NOT NULL DEFAULT 1
            );
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                customer_name TEXT NOT NULL,
                area TEXT NOT NULL,
                fulfillment TEXT NOT NULL,
                status TEXT NOT NULL,
                payment_status TEXT NOT NULL,
                subtotal INTEGER NOT NULL,
                delivery_fee INTEGER NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL REFERENCES orders(id),
                product_id INTEGER NOT NULL REFERENCES products(id),
                farmer_id INTEGER NOT NULL REFERENCES farmers(id),
                product_name TEXT NOT NULL,
                farm_name TEXT NOT NULL,
                unit TEXT NOT NULL,
                unit_price INTEGER NOT NULL,
                quantity INTEGER NOT NULL
            );
            """
        )
        farmer_count = db.execute("SELECT COUNT(*) FROM farmers").fetchone()[0]
        if farmer_count == 0:
            now = datetime.now(timezone.utc).isoformat()
            db.executemany(
                """INSERT INTO farmers(name, farm_name, area, phone, approved, created_at)
                   VALUES (?, ?, ?, ?, 1, ?)""",
                [
                    ("Meera Patel", "Sunrise Acres", "North Valley", "90000 10001", now),
                    ("Arjun Rao", "Riverbend Organics", "East Valley", "90000 10002", now),
                    ("Lakshmi Nair", "Green Basket Farm", "South Valley", "90000 10003", now),
                ],
            )
            db.executemany(
                """INSERT INTO products
                   (farmer_id, name, category, unit, price, quantity, harvest_note)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                [
                    (1, "Heirloom tomatoes", "Vegetables", "500 g", 68, 24, "Picked this morning"),
                    (1, "Baby spinach", "Leafy greens", "250 g", 42, 18, "Harvested at sunrise"),
                    (1, "Sweet corn", "Vegetables", "2 cobs", 55, 16, "Ready for today's basket"),
                    (2, "Tender coconuts", "Fruit", "2 pieces", 90, 14, "Naturally ripened"),
                    (2, "Red onions", "Vegetables", "1 kg", 48, 32, "Farm cured, this week"),
                    (3, "Country eggs", "Dairy & eggs", "6 eggs", 78, 20, "Collected this morning"),
                    (3, "Fresh coriander", "Herbs", "1 bunch", 25, 30, "Cut to order"),
                    (2, "Ripe papaya", "Fruit", "1 piece", 72, 10, "Picked at peak ripeness"),
                ],
            )


def rows_as_dicts(rows: list[sqlite3.Row]) -> list[dict]:
    return [dict(row) for row in rows]


def order_details(db: sqlite3.Connection, order_id: int) -> dict:
    order = db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    result = dict(order)
    result["items"] = rows_as_dicts(
        db.execute(
            "SELECT * FROM order_items WHERE order_id = ? ORDER BY id",
            (order_id,),
        ).fetchall()
    )
    result["total"] = result["subtotal"] + result["delivery_fee"]
    return result


initialize_database()


@app.get("/")
def portal() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/products")
def get_products(
    search: str = Query(default="", max_length=100),
    category: str = Query(default="", max_length=40),
) -> list[dict]:
    conditions = ["p.active = 1", "f.approved = 1"]
    parameters: list[str] = []
    if search.strip():
        conditions.append("(p.name LIKE ? OR f.farm_name LIKE ? OR f.area LIKE ?)")
        term = f"%{search.strip()}%"
        parameters.extend([term, term, term])
    if category and category != "All produce":
        conditions.append("p.category = ?")
        parameters.append(category)
    with closing(connect()) as db:
        rows = db.execute(
            f"""SELECT p.*, f.farm_name, f.area, f.name AS farmer_name
                FROM products p JOIN farmers f ON f.id = p.farmer_id
                WHERE {' AND '.join(conditions)} ORDER BY p.id""",
            parameters,
        ).fetchall()
        return rows_as_dicts(rows)


@app.get("/api/farmers")
def get_farmers() -> list[dict]:
    with closing(connect()) as db:
        rows = db.execute(
            """SELECT f.*, COUNT(p.id) AS product_count
               FROM farmers f LEFT JOIN products p ON p.farmer_id = f.id AND p.active = 1
               GROUP BY f.id ORDER BY f.approved, f.id"""
        ).fetchall()
        return rows_as_dicts(rows)


@app.post("/api/farmers", status_code=201)
def apply_as_farmer(request: FarmerRequest) -> dict:
    with closing(connect()) as db:
        cursor = db.execute(
            """INSERT INTO farmers(name, farm_name, area, phone, created_at)
               VALUES (?, ?, ?, ?, ?)""",
            (
                request.name.strip(),
                request.farm_name.strip(),
                request.area.strip(),
                request.phone.strip(),
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        return dict(db.execute("SELECT * FROM farmers WHERE id = ?", (cursor.lastrowid,)).fetchone())


@app.patch("/api/farmers/{farmer_id}/approve")
def approve_farmer(farmer_id: int) -> dict:
    with closing(connect()) as db:
        cursor = db.execute("UPDATE farmers SET approved = 1 WHERE id = ?", (farmer_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Farmer application not found")
        return dict(db.execute("SELECT * FROM farmers WHERE id = ?", (farmer_id,)).fetchone())


@app.post("/api/products", status_code=201)
def create_product(request: ProductRequest) -> dict:
    with closing(connect()) as db:
        farmer = db.execute(
            "SELECT id FROM farmers WHERE id = ? AND approved = 1", (request.farmer_id,)
        ).fetchone()
        if farmer is None:
            raise HTTPException(status_code=400, detail="Farmer must be approved before listing products")
        cursor = db.execute(
            """INSERT INTO products
               (farmer_id, name, category, unit, price, quantity, harvest_note)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                request.farmer_id,
                request.name.strip(),
                request.category.strip(),
                request.unit.strip(),
                request.price,
                request.quantity,
                request.harvest_note.strip(),
            ),
        )
        product = db.execute(
            """SELECT p.*, f.farm_name, f.area, f.name AS farmer_name
               FROM products p JOIN farmers f ON f.id = p.farmer_id WHERE p.id = ?""",
            (cursor.lastrowid,),
        ).fetchone()
        return dict(product)


@app.get("/api/orders")
def get_orders(farmer_id: int | None = None) -> list[dict]:
    with closing(connect()) as db:
        if farmer_id is None:
            rows = db.execute("SELECT id FROM orders ORDER BY id DESC").fetchall()
        else:
            rows = db.execute(
                """SELECT DISTINCT o.id FROM orders o JOIN order_items i ON i.order_id = o.id
                   WHERE i.farmer_id = ? ORDER BY o.id DESC""",
                (farmer_id,),
            ).fetchall()
        return [order_details(db, row["id"]) for row in rows]


@app.post("/api/orders", status_code=201)
def checkout(request: CheckoutRequest) -> dict:
    requested_quantities: dict[int, int] = {}
    for item in request.items:
        requested_quantities[item.product_id] = (
            requested_quantities.get(item.product_id, 0) + item.quantity
        )

    with closing(connect()) as db:
        db.execute("BEGIN IMMEDIATE")
        try:
            items = []
            subtotal = 0
            farmer_ids: set[int] = set()
            for product_id, quantity in requested_quantities.items():
                product = db.execute(
                    """SELECT p.*, f.farm_name FROM products p
                       JOIN farmers f ON f.id = p.farmer_id
                       WHERE p.id = ? AND p.active = 1 AND f.approved = 1""",
                    (product_id,),
                ).fetchone()
                if product is None:
                    raise HTTPException(status_code=404, detail="A product in your basket is no longer available")
                if product["quantity"] < quantity:
                    raise HTTPException(
                        status_code=409,
                        detail=f"Only {product['quantity']} {product['unit']} left for {product['name']}",
                    )
                farmer_ids.add(product["farmer_id"])
                subtotal += product["price"] * quantity
                items.append((product, quantity))

            if len(farmer_ids) > 1:
                raise HTTPException(
                    status_code=400,
                    detail="Please place a separate order for each farm so fulfillment can be tracked correctly",
                )
            delivery_fee = 0 if request.fulfillment == "pickup" else (35 if subtotal < 499 else 0)
            order_code = f"FTH-{uuid4().hex[:6].upper()}"
            cursor = db.execute(
                """INSERT INTO orders
                   (code, customer_name, area, fulfillment, status, payment_status,
                    subtotal, delivery_fee, created_at)
                   VALUES (?, ?, ?, ?, 'placed', 'simulated_paid', ?, ?, ?)""",
                (
                    order_code,
                    request.customer_name.strip(),
                    request.area.strip(),
                    request.fulfillment,
                    subtotal,
                    delivery_fee,
                    datetime.now(timezone.utc).isoformat(),
                ),
            )
            order_id = cursor.lastrowid
            for product, quantity in items:
                changed = db.execute(
                    "UPDATE products SET quantity = quantity - ? WHERE id = ? AND quantity >= ?",
                    (quantity, product["id"], quantity),
                )
                if changed.rowcount != 1:
                    raise HTTPException(status_code=409, detail="Availability changed. Refresh your basket.")
                db.execute(
                    """INSERT INTO order_items
                       (order_id, product_id, farmer_id, product_name, farm_name, unit, unit_price, quantity)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        order_id,
                        product["id"],
                        product["farmer_id"],
                        product["name"],
                        product["farm_name"],
                        product["unit"],
                        product["price"],
                        quantity,
                    ),
                )
            db.commit()
            return order_details(db, order_id)
        except Exception:
            db.rollback()
            raise


STATUS_TRANSITIONS = {
    "placed": {"accepted", "cancelled"},
    "accepted": {"packing", "cancelled"},
    "packing": {"ready", "cancelled"},
    "ready": {"out_for_delivery", "delivered"},
    "out_for_delivery": {"delivered"},
    "delivered": set(),
    "cancelled": set(),
}


@app.patch("/api/orders/{order_id}/status")
def update_order_status(order_id: int, request: OrderStatusRequest) -> dict:
    with closing(connect()) as db:
        db.execute("BEGIN IMMEDIATE")
        try:
            order = db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
            if order is None:
                raise HTTPException(status_code=404, detail="Order not found")
            if request.status not in STATUS_TRANSITIONS[order["status"]]:
                raise HTTPException(
                    status_code=409,
                    detail=f"Cannot move an order from {order['status']} to {request.status}",
                )
            db.execute("UPDATE orders SET status = ? WHERE id = ?", (request.status, order_id))
            if request.status == "cancelled":
                db.execute(
                    """UPDATE products SET quantity = quantity + (
                           SELECT quantity FROM order_items
                           WHERE order_items.product_id = products.id AND order_items.order_id = ?
                       ) WHERE id IN (SELECT product_id FROM order_items WHERE order_id = ?)""",
                    (order_id, order_id),
                )
                db.execute("UPDATE orders SET payment_status = 'simulated_refund' WHERE id = ?", (order_id,))
            db.commit()
            return order_details(db, order_id)
        except Exception:
            db.rollback()
            raise


@app.get("/api/metrics")
def get_metrics() -> dict:
    with closing(connect()) as db:
        farmers = db.execute(
            "SELECT COUNT(*) AS total, SUM(CASE WHEN approved = 0 THEN 1 ELSE 0 END) AS pending FROM farmers"
        ).fetchone()
        products = db.execute("SELECT COUNT(*) AS total, SUM(quantity) AS available FROM products WHERE active = 1").fetchone()
        orders = db.execute(
            """SELECT COUNT(*) AS total,
                      SUM(CASE WHEN status NOT IN ('delivered', 'cancelled') THEN 1 ELSE 0 END) AS active,
                      COALESCE(SUM(CASE WHEN status = 'delivered' THEN subtotal ELSE 0 END), 0) AS sales
               FROM orders"""
        ).fetchone()
        return {
            "farmers": farmers["total"] or 0,
            "pending_farmers": farmers["pending"] or 0,
            "products": products["total"] or 0,
            "units_available": products["available"] or 0,
            "orders": orders["total"] or 0,
            "active_orders": orders["active"] or 0,
            "sales": orders["sales"] or 0,
        }
"""
data_store.py
-------------
Simulated data layer for NexusCommerce.

In a real deployment this would connect to a database, a pricing API,
a competitor-scraping service, and an ads platform. For the hackathon
demo, we simulate realistic data in-memory so the three agents have
something to react to.
"""

import random

random.seed(42)  # reproducible demo runs

PRODUCTS = [
    {
        "sku": "NC-1001",
        "name": "Wireless Earbuds Pro",
        "our_price": 59.99,
        "cost": 28.00,
        "stock": 42,
        "daily_sales_avg": 15,
        "competitor_prices": [54.99, 62.50, 58.00],
    },
    {
        "sku": "NC-1002",
        "name": "Smart Fitness Band",
        "our_price": 39.99,
        "cost": 18.50,
        "stock": 120,
        "daily_sales_avg": 8,
        "competitor_prices": [42.99, 41.00, 39.50],
    },
    {
        "sku": "NC-1003",
        "name": "Portable Blender",
        "our_price": 24.99,
        "cost": 11.00,
        "stock": 9,
        "daily_sales_avg": 20,
        "competitor_prices": [26.99, 23.50, 25.00],
    },
    {
        "sku": "NC-1004",
        "name": "LED Desk Lamp",
        "our_price": 19.99,
        "cost": 7.50,
        "stock": 75,
        "daily_sales_avg": 5,
        "competitor_prices": [21.99, 18.99, 20.50],
    },
]

TREND_KEYWORDS = [
    "back-to-school", "summer travel essentials", "work-from-home upgrade",
    "self-care Sunday", "budget-friendly tech", "gift under $50",
]


def get_products():
    """Return a fresh copy of the product catalog."""
    return [dict(p) for p in PRODUCTS]


def simulate_daily_sales(product):
    """Randomly simulate how many units sold today, based on average."""
    avg = product["daily_sales_avg"]
    return max(0, int(random.gauss(avg, avg * 0.3)))

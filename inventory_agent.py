"""
inventory_agent.py
-------------------
The Inventory Agent looks at current stock and recent/simulated sales
velocity to predict when a product will run out, and automatically
places a reorder if it's below a safety threshold.

Strategy:
- days_left = stock / daily_sales_avg
- If days_left < REORDER_THRESHOLD_DAYS, trigger a reorder for enough
  units to cover TARGET_COVERAGE_DAYS of sales.
"""

from data_store import simulate_daily_sales

REORDER_THRESHOLD_DAYS = 5
TARGET_COVERAGE_DAYS = 14


class InventoryAgent:
    name = "Inventory Agent"

    def analyze(self, product):
        sold_today = simulate_daily_sales(product)
        product["stock"] = max(0, product["stock"] - sold_today)

        daily_avg = max(product["daily_sales_avg"], 1)
        days_left = round(product["stock"] / daily_avg, 1)

        if days_left < REORDER_THRESHOLD_DAYS:
            reorder_qty = int(daily_avg * TARGET_COVERAGE_DAYS - product["stock"])
            action = "REORDER"
            reason = f"only {days_left} days of stock left (threshold: {REORDER_THRESHOLD_DAYS})"
        else:
            reorder_qty = 0
            action = "OK"
            reason = f"{days_left} days of stock remaining — healthy"

        return {
            "agent": self.name,
            "sku": product["sku"],
            "product": product["name"],
            "units_sold_today": sold_today,
            "current_stock": product["stock"],
            "days_left": days_left,
            "action": action,
            "reorder_qty": reorder_qty,
            "reason": reason,
        }

    def run(self, products):
        results = []
        for product in products:
            decision = self.analyze(product)
            if decision["action"] == "REORDER":
                product["stock"] += decision["reorder_qty"]
            results.append(decision)
        return results

"""
market_agent.py
----------------
The Market Agent watches competitor prices for each product and
recommends (or auto-applies) a price adjustment to protect margin
while staying competitive.

Strategy (simple, explainable rule-based logic for the demo):
- Find the average competitor price.
- If our price is more than 5% above the average, drop price toward
  the average (undercut slightly) but never below cost + 15% margin.
- If our price is more than 5% below the average, raise price to
  capture more margin, staying under the average.
- Otherwise, hold price.
"""

MIN_MARGIN_PCT = 0.15  # never sell below cost + 15%


class MarketAgent:
    name = "Market Agent"

    def analyze(self, product):
        comp_prices = product["competitor_prices"]
        avg_comp = sum(comp_prices) / len(comp_prices)
        our_price = product["our_price"]
        cost = product["cost"]
        min_price = round(cost * (1 + MIN_MARGIN_PCT), 2)

        diff_pct = (our_price - avg_comp) / avg_comp

        if diff_pct > 0.05:
            new_price = max(min_price, round(avg_comp * 0.98, 2))
            action = "LOWER"
            reason = f"priced {diff_pct:.0%} above competitor average (${avg_comp:.2f})"
        elif diff_pct < -0.05:
            new_price = round(avg_comp * 0.99, 2)
            action = "RAISE"
            reason = f"priced {abs(diff_pct):.0%} below competitor average (${avg_comp:.2f}) — capturing margin"
        else:
            new_price = our_price
            action = "HOLD"
            reason = f"within 5% of competitor average (${avg_comp:.2f})"

        return {
            "agent": self.name,
            "sku": product["sku"],
            "product": product["name"],
            "action": action,
            "old_price": our_price,
            "new_price": new_price,
            "reason": reason,
        }

    def run(self, products):
        results = []
        for product in products:
            decision = self.analyze(product)
            if decision["action"] != "HOLD":
                product["our_price"] = decision["new_price"]
            results.append(decision)
        return results

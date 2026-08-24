"""
growth_agent.py
----------------
The Growth Agent picks a trending theme for each product and generates
short, personalized ad copy plus a suggested campaign budget.

For the hackathon demo, ad copy is generated from templates driven by
the product's stock level and price. In a production version this
would call an LLM (e.g. the Claude API) with real trend data.
"""

import random
from data_store import TREND_KEYWORDS


class GrowthAgent:
    name = "Growth Agent"

    def generate_campaign(self, product):
        trend = random.choice(TREND_KEYWORDS)
        urgency = "Low stock — grab yours now!" if product["stock"] < 15 else "Now trending!"

        headline = f"{product['name']}: {urgency}"
        body = (
            f"Perfect for your {trend} plans. "
            f"Get the {product['name']} for just ${product['our_price']:.2f} — "
            f"a favorite this season."
        )

        # Simple budget heuristic: invest more in high-margin, high-stock items
        margin = product["our_price"] - product["cost"]
        budget = round(margin * product["daily_sales_avg"] * 0.5, 2)

        return {
            "agent": self.name,
            "sku": product["sku"],
            "product": product["name"],
            "trend_theme": trend,
            "headline": headline,
            "ad_copy": body,
            "suggested_daily_budget": budget,
        }

    def run(self, products):
        return [self.generate_campaign(p) for p in products]

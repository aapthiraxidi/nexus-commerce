"""
main.py
-------
NexusCommerce coordinator.

Runs the Market Agent, Growth Agent, and Inventory Agent over the
product catalog and prints a combined report simulating one "day" of
autonomous operation.

Run with:
    python main.py
"""

from data_store import get_products
from market_agent import MarketAgent
from growth_agent import GrowthAgent
from inventory_agent import InventoryAgent


def line(char="-", width=64):
    print(char * width)


def print_header():
    line("=")
    print("  NEXUSCOMMERCE — Autonomous AI Agent Network")
    print("  Simulated daily run")
    line("=")


def print_market_results(results):
    print("\n[Market Agent] Pricing decisions")
    line()
    for r in results:
        print(f"- {r['product']} ({r['sku']})")
        print(f"    {r['action']}: ${r['old_price']:.2f} -> ${r['new_price']:.2f}")
        print(f"    Reason: {r['reason']}")


def print_growth_results(results):
    print("\n[Growth Agent] Campaigns generated")
    line()
    for r in results:
        print(f"- {r['product']} ({r['sku']})  | theme: {r['trend_theme']}")
        print(f"    Headline: {r['headline']}")
        print(f"    Ad copy:  {r['ad_copy']}")
        print(f"    Suggested daily budget: ${r['suggested_daily_budget']:.2f}")


def print_inventory_results(results):
    print("\n[Inventory Agent] Stock status")
    line()
    for r in results:
        print(f"- {r['product']} ({r['sku']})")
        print(f"    Sold today: {r['units_sold_today']} | Stock: {r['current_stock']} "
              f"| Days left: {r['days_left']}")
        if r["action"] == "REORDER":
            print(f"    >>> AUTO-REORDER TRIGGERED: +{r['reorder_qty']} units")
        print(f"    Reason: {r['reason']}")


def print_summary(market_results, inventory_results):
    price_changes = sum(1 for r in market_results if r["action"] != "HOLD")
    reorders = sum(1 for r in inventory_results if r["action"] == "REORDER")
    total_reordered_units = sum(r["reorder_qty"] for r in inventory_results)

    print("\n[Summary] Autonomous actions taken today")
    line()
    print(f"- Prices adjusted:     {price_changes}")
    print(f"- Reorders triggered:  {reorders} ({total_reordered_units} units)")
    print("- Manual work required: 0 (fully autonomous)")
    line("=")


def main():
    print_header()
    products = get_products()

    market_agent = MarketAgent()
    growth_agent = GrowthAgent()
    inventory_agent = InventoryAgent()

    # Agents "collaborate" by acting on the same shared product state,
    # in sequence: pricing first, then growth campaigns reflect the
    # new prices, then inventory checks stock against sales.
    market_results = market_agent.run(products)
    growth_results = growth_agent.run(products)
    inventory_results = inventory_agent.run(products)

    print_market_results(market_results)
    print_growth_results(growth_results)
    print_inventory_results(inventory_results)
    print_summary(market_results, inventory_results)


if __name__ == "__main__":
    main()

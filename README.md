# nexus-commerce

E-commerce brands lose billions to inefficient pricing, high customer
acquisition costs, and slow inventory management. nexus-commerce solves
this by deploying a network of specialized, collaborative AI agents
that eliminate manual overhead, optimize marketing spend, and maximize
revenue autonomously.

## The Agents

- **Market Agent** — monitors competitor prices for each product and
  dynamically adjusts pricing to stay competitive while protecting margin.
- **Growth Agent** — generates hyper-personalized ad copy and campaign
  budgets based on real-time trends and stock urgency.
- **Inventory Agent** — predicts stock shortages from sales velocity
  and automatically triggers reorders before a product runs out.

All three agents act on a shared product catalog in sequence, so
pricing decisions inform ad campaigns, and inventory decisions close
the loop — a simple example of collaborative multi-agent automation.

## Project Objectives

- Build a Market Agent that tracks competitor pricing and auto-adjusts margins
- Build a Growth Agent that generates personalized ad copy and campaigns from real-time trends
- Build an Inventory Agent that predicts shortages and automates reordering
- Connect all three agents so they collaborate on shared data and reduce manual overhead

## How to Run

Requires Python 3.8+, no external dependencies.

```
python main.py
```

This simulates one day of autonomous operation across a sample product
catalog (in `data_store.py`) and prints a report of every decision
each agent made.

## Project Structure

```
nexus-commerce/
├── main.py            # Coordinator: runs all agents, prints report
├── market_agent.py     # Pricing logic
├── growth_agent.py      # Ad copy & campaign generation
├── inventory_agent.py    # Stock prediction & reordering
├── data_store.py        # Simulated product/competitor/sales data
└── README.md
```

## Notes for Judges

This demo uses simulated/mock data (competitor prices, sales velocity)
to keep the demo self-contained and runnable without external API
keys. The agent logic — rule-based pricing thresholds, sales-velocity
forecasting, and templated ad generation — is real and could be
swapped for live data sources (e.g. a pricing API, a sales database,
or an LLM like Claude for ad copy generation) with no changes to the
coordination structure.

## Sample Output
Wireless Earbuds Pro (NC-1001)
Sold today: 14 | Stock: 28 | Days left: 1.9

AUTO-REORDER TRIGGERED: +182 units
Reason: only 1.9 days of stock left (threshold: 5)

Portable Blender (NC-1003)
Sold today: 19 | Stock: 0 | Days left: 0.0

AUTO-REORDER TRIGGERED: +280 units
Reason: only 0.0 days of stock left (threshold: 5)

### Agent Responses

- **Market Agent** → Adjusted prices based on competitor data to protect margins.
- **Growth Agent** → Generated ad copy for trending products (e.g., LED Desk Lamp campaign).
- **Inventory Agent** → Predicted shortages and triggered reorders (e.g., Portable Blender restock).

![Sample Output Screenshot](images/Output.png)



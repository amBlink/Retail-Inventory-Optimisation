# StockScope — Retail Inventory Optimisation

## Overview
Which products need replenishment, and where is too much capital tied up? This project reviews a synthetic inventory snapshot of 120 SKUs across four retail categories.

![Static analysis preview](preview.png)

## Features
- Category and stockout-risk filters, KPI cards and a ranked replenishment queue.
- Reorder and excess inventory calculations in Python, SQLite and JavaScript.
- Category-level stockout risk comparison.

## Technology Stack
Python 3.10+, SQLite, HTML, CSS, JavaScript. Node.js is optional for tests.

## How to Run
Open `index.html` in a browser (no server or internet required). Run `python analysis.py` for the SQL/Python reconciliation and `node test.js` for dashboard logic tests. No external Python dependencies.

## Data dictionary
| Field | Meaning |
|---|---|
| sku | Unique product identifier |
| category | Retail product group |
| daily_demand | Assumed average units sold per day |
| lead_days | Assumed supplier lead time in days |
| buffer_days | Additional demand coverage in days |
| on_hand | Units physically available |
| on_order | Units already ordered |
| unit_cost | Purchase cost per unit in INR |

## Method
Target = daily demand × (lead days + buffer days). Inventory position = on hand + on order. Proposed reorder = max(0, target − position). Excess = max(0, position − 2 × target). Risk means on-hand units are below expected lead-time demand. The risk flag ignores arrival dates because they are unavailable; it is a screening signal, not a forecast. Excess includes incoming stock, so it represents potential exposure rather than cash recoverable today.

## Findings
- 24 of 120 SKUs (20%) are flagged for stockout risk; personal care accounts for 11 of those 24.
- 27 SKUs require replenishment under the illustrative policy, costing ₹346,605.
- 50 SKUs have excess inventory position worth ₹1,006,590 at purchase cost.
- Python, SQLite and JavaScript totals agree.

## Project Scope
All data is synthetic, generated for a single illustrative snapshot. Demand and lead times are fixed assumptions; seasonality, minimum order quantities, order arrival dates and supplier constraints are excluded. The target and excess threshold are chosen for demonstration, not statistically optimized.

## Skills Demonstrated
Inventory analysis, SQL aggregation, Python validation, working-capital reporting, dashboard development and business recommendations.

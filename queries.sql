WITH base AS (SELECT *, daily_demand*(lead_days+buffer_days) AS target, on_hand+on_order AS position FROM inventory)
SELECT COUNT(*), SUM(CASE WHEN on_hand<daily_demand*lead_days THEN 1 ELSE 0 END), SUM(MAX(0,target-position)*unit_cost), SUM(MAX(0,position-2*target)*unit_cost) FROM base;

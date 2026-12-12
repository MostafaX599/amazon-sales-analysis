# Business insights

Scope: 250 orders, 2 February to 2 April 2025. Currency is not stated in the data; USD is assumed. The data looks synthetic (see the quality report), so read these as a demonstration of method, not as facts about Amazon.

## Findings

1. **Only 36% of order value is completed.** Gross value is 243,845: Completed 88,530 (36.3%), Pending 90,285 (37.0%), Cancelled 65,030 (26.7%). Reporting gross value as "sales" would overstate completed revenue about 2.75 times.
2. **Old orders are still Pending.** 39 February orders worth 50,560 were Pending at the end of the data, at least 33 days after ordering (assuming status was recorded no earlier than the last order date).
3. **Payment method is associated with order status** (chi-square p = 0.004, Cramer's V = 0.21). Gift Card: 14% completed, 43% cancelled (n = 42). PayPal: 50% completed (n = 60). Amazon Pay: 17% cancelled (n = 41). This is the only one of five tests that stands out, and it survives a Bonferroni threshold of 0.01. It is a correlation: it does not show that the payment method causes cancellation.
4. **Value is concentrated in high-priced products.** Refrigerator, Laptop and Smartphone give 76% of gross value. Electronics (53%) and Home Appliances (43%) together give 96%. This follows largely from their unit prices.
5. **Category, product, city and price tier show no reliable difference in status mix** (p = 0.77, 0.84, 0.11, 0.81). Washing Machine (50% cancelled, 8 of 16) and Los Angeles (53%, 9 of 17) look high, but their intervals are very wide.
6. **No visible trend.** February and March both average about 4.2 orders a day. April has only two days, so it must not be compared as a month.

## Recommendations

| Action | Why | How to judge it |
|---|---|---|
| Audit Pending orders older than an agreed limit (for example 7 days) | Finding 2 | Count and value of overdue Pending orders |
| Investigate the Gift Card flow (balance checks, payment failures, fraud rules) | Finding 3 | Gift Card completion rate on new data |
| Make Completed revenue the headline KPI | Finding 1 | One agreed revenue definition |
| Record cancellation reason and status timestamps | Causes cannot be analysed now | Share of cancellations with a reason |

## Questions for decision-makers

- Is Pending a real backlog or a status that is never updated?
- Does Cancelled include payment failures?
- Are refunds and returns tracked anywhere?

import os
import sys
import numpy as np
import pandas as pd

month = sys.argv[1]                      # example: 2026-01
for folder in ["spend", "leads", "touchpoints", "orders"]:
    os.makedirs(f"data/{folder}", exist_ok=True)

rng = np.random.default_rng(int(month.replace("-", "")))
period = pd.Period(month)
days = pd.date_range(period.start_time, periods=period.days_in_month)

# paid campaigns: channel, campaign, daily budget (INR), cost per lead (INR)
campaigns = [
    ("Instagram", "Festive Collection", 5000, 140),
    ("Instagram", "New Arrivals", 3500, 120),
    ("Facebook", "Festive Collection", 3500, 160),
    ("Google Search", "Brand Keywords", 3000, 90),
    ("Google Search", "Saree Keywords", 4500, 170),
    ("Influencer", "Wedding Season", 6000, 220),
    ("Email", "Newsletter", 800, 40),
]
season = {10: 1.6, 11: 1.6, 12: 1.3, 1: 1.3, 2: 1.2}.get(period.month, 1.0)
extra_channels = ["Instagram", "Facebook", "Google Search", "Email", "Organic"]

spend, leads, touches, orders = [], [], [], []
lead_id = int(period.year * 1000000 + period.month * 10000)   # unique ids per month
order_id = lead_id

for day in days:
    for channel, campaign, budget, cpl in campaigns:
        amount = round(budget * season * rng.uniform(0.8, 1.2), 2)
        spend.append((day.date(), channel, campaign, amount))
        starters = [(channel, campaign)] * rng.poisson(amount / cpl)
        if channel == "Instagram" and campaign == "New Arrivals":
            starters += [("Organic", "Organic")] * rng.poisson(6)
        for first_channel, first_campaign in starters:
            lead_id += 1
            leads.append((lead_id, day.date()))
            chain = [(first_channel, first_campaign)]
            while len(chain) < 3 and rng.random() < 0.45:
                extra = rng.choice(extra_channels)
                chain.append((extra, extra if extra == "Organic" else "Retargeting"))
            for n, (c, camp) in enumerate(chain, start=1):
                touches.append((lead_id, n, day.date(), c, camp))
            if rng.random() < 0.05 + 0.04 * (len(chain) - 1):
                order_id += 1
                gap = int(rng.integers(0, 10))
                revenue = round(float(rng.lognormal(7.9, 0.4)) / 10) * 10
                orders.append((order_id, lead_id, (day + pd.Timedelta(days=gap)).date(), revenue))

pd.DataFrame(spend, columns=["date", "channel", "campaign", "spend"]).to_csv(f"data/spend/spend_{month}.csv", index=False)
pd.DataFrame(leads, columns=["lead_id", "lead_date"]).to_csv(f"data/leads/leads_{month}.csv", index=False)
pd.DataFrame(touches, columns=["lead_id", "touch_no", "touch_date", "channel", "campaign"]).to_csv(f"data/touchpoints/touchpoints_{month}.csv", index=False)
pd.DataFrame(orders, columns=["order_id", "lead_id", "order_date", "revenue"]).to_csv(f"data/orders/orders_{month}.csv", index=False)
print(f"{month}: {len(leads)} leads, {len(orders)} orders, spend Rs {sum(s[3] for s in spend):,.0f}")
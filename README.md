Marketing Attribution Dashboard: User Guide

Purpose
Shows which marketing channels and campaigns bring leads and revenue for a D2C ethnic-wear brand (sample data, Jan 2026 to Jan 2027).

How to read it
- Cards (top): Total Revenue, Total Leads, Cost per Lead (spend / leads) and ROAS (revenue / spend).
- Total Leads chart: leads per day.
- Total Spend chart: spend by channel.
- Attribution chart: revenue credited to each channel by three models.
    First touch: credit to the channel that first reached the customer.
    Last touch: credit to the channel just before the order.
    Linear: credit shared equally across all touches.
- Campaign table: spend, revenue, leads and ROAS for each campaign.

Filters
Tick a channel or month on the left to filter. Untick to clear it. Click empty space to remove any highlight.

Update with next month's data (one step)
1. Run: python update_data.py (creates the next month's files in the data folder).
2. In Power BI, click Home, then Refresh.
All visuals update.

Notes
- Data is sample data created by make_data.py.
- Organic has no ad spend, so it is not in the campaign table.
- With a channel selected, the cards count every lead that touched that channel, so use the table and attribution chart to compare channels.
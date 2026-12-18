from types import SimpleNamespace
import pandas as pd

REGIONS = ["North America", "Europe", "APAC"]

def kpis(region, quarter):
    return SimpleNamespace(
        revenue="€120,000",
        revenue_delta="+8%",
        orders="1,420",
        orders_delta="+5%",
        aov="€84.50",
        aov_delta="+2%",
    )

def by_month(region):
    return pd.DataFrame({
        "month": ["Jan", "Feb", "Mar", "Apr"],
        "revenue": [30000, 35000, 28000, 40000],
    })
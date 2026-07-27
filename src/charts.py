import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def create_revenue_chart(data: pd.DataFrame) -> go.Figure:
    """Create a monthly revenue chart."""
    monthly_revenue = (
        data.groupby("date", as_index=False)["revenue"]
        .sum()
        .sort_values("date")
    )

    return px.line(
        monthly_revenue,
        x="date",
        y="revenue",
        markers=True,
        title="Umsatzentwicklung",
        labels={
            "date": "Monat",
            "revenue": "Umsatz",
        },
    )


def create_region_chart(data: pd.DataFrame) -> go.Figure:
    """Create a revenue chart grouped by region."""
    regional_revenue = (
        data.groupby("region", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
    )

    return px.bar(
        regional_revenue,
        x="region",
        y="revenue",
        title="Umsatz nach Region",
        labels={
            "region": "Region",
            "revenue": "Umsatz",
        },
    )
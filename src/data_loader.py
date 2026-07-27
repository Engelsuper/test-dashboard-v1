from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "sales_demo.csv"


def load_sales_data() -> pd.DataFrame:
    """Load and validate the demo sales data."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Die Datendatei wurde nicht gefunden: {DATA_FILE}"
        )

    data = pd.read_csv(DATA_FILE, parse_dates=["date"])

    required_columns = {
        "date",
        "region",
        "product",
        "category",
        "revenue",
        "orders",
        "customers",
    }

    missing_columns = required_columns.difference(data.columns)

    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Fehlende Spalten in der CSV-Datei: {missing}")

    return data
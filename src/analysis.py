"""Task 1: cleaning, metrics and charts."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "outputs"

def load_orders():
    orders = pd.read_csv(DATA / "orders.csv").drop_duplicates()
    orders["order_date"] = pd.to_datetime(orders["order_date"])
    df = orders.merge(pd.read_csv(DATA / "products.csv"), on="product_id",
                      validate="many_to_one")
    df["revenue"] = df.units * df.price_pkr * (1 - df.discount_pct / 100)
    return df

def completed():
    df = load_orders()
    return df[df.status == "Completed"]  # returned/cancelled earn no revenue

def product_revenue():
    return (completed().groupby("product_name")[["units", "revenue"]].sum()
            .sort_values("revenue", ascending=False))

def monthly_sales():
    return completed().groupby(completed().order_date.dt.strftime("%Y-%m"))["revenue"].sum()

def save_bar(series, title, filename):
    ax = series.plot.bar(figsize=(9, 5), title=title, color="#2a7f62")
    ax.set_xlabel("")
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=150)
    plt.close()

def make_charts():
    OUT.mkdir(exist_ok=True)
    c = completed()
    save_bar(product_revenue().revenue / 1e6, "Revenue by product (PKR millions)", "product_revenue.png")
    save_bar(monthly_sales() / 1e6, "Monthly revenue (PKR millions)", "monthly_sales.png")
    save_bar(c.groupby("city").revenue.sum().sort_values() / 1e6, "Revenue by city (PKR millions)", "city_revenue.png")
    save_bar(load_orders().status.value_counts(), "Orders by status", "order_status.png")

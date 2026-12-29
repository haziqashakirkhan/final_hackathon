"""Task 1: rule-based review classification (the data has only 25 unique texts)."""
import pandas as pd
from .analysis import DATA, OUT, completed, load_orders, save_bar

# First match wins.
RULES = {
    "Positive Feedback": ["works perfectly", "great value", "excellent", "satisfied", "purchase again"],
    "Billing": ["refund", "charged", "invoice", "discount"],
    "Order Fulfillment": ["missing", "wrong product", "different colour", "box was empty"],
    "Delivery": ["late", "postponed", "courier", "tracking", "wrong address"],
    "Product Defect": ["cracked", "switching off", "button is broken", "overheats", "stopped working"],
}

def classify(text):
    t = text.lower()
    for label, words in RULES.items():
        if any(w in t for w in words):
            return label
    return "Unclassified"  # never guess; review these by hand

def classified_reviews():
    reviews = pd.read_csv(DATA / "reviews.csv")
    reviews["category"] = reviews.review_text.map(classify)
    orders = load_orders()[["order_id", "product_name", "city"]]
    return reviews.merge(orders, on="order_id", how="left", validate="many_to_one")

def defect_rates():
    """Defect complaints per 100 completed orders of each product."""
    r = classified_reviews()
    t = pd.DataFrame({
        "defects": r[r.category == "Product Defect"].product_name.value_counts(),
        "orders": completed().product_name.value_counts(),
    }).fillna(0)
    t["rate_per_100"] = (100 * t.defects / t.orders).round(2)
    return t.sort_values("rate_per_100", ascending=False)

def save_outputs():
    OUT.mkdir(exist_ok=True)
    r = classified_reviews()
    r.to_csv(OUT / "classified_reviews.csv", index=False)
    save_bar(r.category.value_counts(), "Reviews by category", "review_categories.png")
    save_bar(defect_rates().rate_per_100, "Defect complaints per 100 completed orders", "defect_rates.png")

from src import analysis, classify
from src.agents import manager

def test_duplicates_removed():
    df = analysis.load_orders()
    assert len(df) == 5000 and df.order_id.is_unique

def test_every_review_is_classified():
    r = classify.classified_reviews()
    assert len(r) == 1200 and "Unclassified" not in set(r.category)

def test_headline_results():
    assert analysis.product_revenue().index[0] == "Cooler"
    assert classify.defect_rates().index[0] == "Earbuds"

def test_manager_routing(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    plan, _ = manager("Which products should management investigate first?")
    assert plan == ["analyst", "classification", "recommendation"]

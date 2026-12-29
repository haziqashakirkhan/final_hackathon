"""Task 3: a Manager delegating to four specialist agents."""
import json
import re
from . import analysis, classify, rag
from .llm import ask

def data_analyst(q):
    top = analysis.product_revenue()
    return (f"Top product by revenue: {top.index[0]} (PKR {top.revenue.iloc[0]:,.0f}).\n\n"
            f"Revenue by product:\n{top.round(0).to_string()}\n\n"
            f"Monthly revenue:\n{analysis.monthly_sales().round(0).to_string()}")

def classification(q):
    r, d = classify.classified_reviews(), classify.defect_rates()
    most = d.defects.idxmax()
    return (f"Most defect complaints: {most} ({int(d.defects[most])}). "
            f"Highest defect rate: {d.index[0]} ({d.rate_per_100.iloc[0]} per 100 completed orders).\n\n"
            f"Categories:\n{r.category.value_counts().to_string()}\n\nDefects by product:\n{d.to_string()}")

def knowledge(q):
    return rag.answer(q)

def recommendation(q, findings):
    policies = "\n".join(f"[{c['id']}] {c['text']}" for c in rag.load_chunks())
    facts = "\n\n".join(findings.values())
    reply = ask("Give 3-5 prioritised recommendations using only these findings and policies. "
                "Quote numbers exactly, cite policy ids in brackets, and do not invent causes.",
                f"Question: {q}\n\nFindings:\n{facts}\n\nPolicies:\n{policies}")
    if reply:
        return reply
    d = classify.defect_rates().head(3)
    lines = [f"{i}. Investigate {name}: {row.rate_per_100} defect complaints per 100 orders."
             for i, (name, row) in enumerate(d.iterrows(), 1)]
    return "\n".join(lines + ["Check these units against the warranty rules [Warranty_Policy#1]."])

AGENTS = {"analyst": data_analyst, "classification": classification, "knowledge": knowledge}
KEYWORDS = {
    "analyst": r"revenue|sales|sold|trend|month|top.perform",
    "classification": r"complain|review|classif",
    "knowledge": r"polic|refund|return|replace|warranty|deliver|billing|charge|missing",
    "recommendation": r"recommend|improv|investigat|priorit|management",
}

def manager(q):
    plan = []
    reply = ask('Return only a JSON list of agents needed, from "analyst" (sales figures), '
                '"classification" (reviews, complaints, defects), "knowledge" (company policy), '
                '"recommendation" (advice or priorities).', q)
    try:
        plan = [a for a in json.loads(reply) if a in KEYWORDS]
    except (TypeError, ValueError):
        pass
    plan = plan or [a for a, p in KEYWORDS.items() if re.search(p, q.lower())] or ["knowledge"]
    if "recommendation" in plan:
        plan = ["analyst", "classification"] + (["knowledge"] if "knowledge" in plan else []) + ["recommendation"]
    findings = {}
    for name in plan:
        findings[name] = recommendation(q, findings) if name == "recommendation" else AGENTS[name](q)
    return plan, findings

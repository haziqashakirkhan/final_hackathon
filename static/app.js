const $ = (id) => document.getElementById(id);
const el = (tag, text = "", cls = "") => Object.assign(document.createElement(tag), { textContent: text, className: cls });
const NAMES = { analyst: "Data analyst", classification: "Classification", knowledge: "Knowledge", recommendation: "Recommendation" };
const EXAMPLES = [
  "Which product generated the highest revenue?",
  "Which product received the most defect complaints?",
  "What is the company's refund policy?",
  "Which products should management investigate first?",
  "Can a customer replace defective earbuds after five days?",
  "Analyze customer complaints and recommend improvements based on company policies.",
];

async function api(url, options) {
  const res = await fetch(url, options);
  if (!res.ok) throw new Error(`Request failed (${res.status})`);
  return res.json();
}

async function ask(question) {
  const buttons = document.querySelectorAll("button");
  buttons.forEach((b) => (b.disabled = true));
  $("answer").hidden = false;
  $("route").replaceChildren(el("li", "Manager is working"));
  $("findings").replaceChildren();
  try {
    const data = await api("/api/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });
    $("route").replaceChildren(el("li", "Manager"), ...data.plan.map((a) => el("li", NAMES[a])));
    // final agent's answer goes first
    [...data.plan].reverse().forEach((name) => {
      const card = el("article");
      const isTable = name === "analyst" || name === "classification";
      card.append(el("h3", NAMES[name]), el("pre", data.findings[name], isTable ? "table" : ""));
      $("findings").append(card);
    });
  } catch (err) {
    $("route").replaceChildren();
    $("findings").replaceChildren(el("article", `${err.message}. Check the server terminal and try again.`));
  } finally {
    buttons.forEach((b) => (b.disabled = false));
  }
}

function chart(title, items, format) {
  const box = el("section");
  box.append(el("h2", title));
  const max = Math.max(...items.map((i) => i.value));
  items.forEach(({ label, value }) => {
    const row = el("div", "", "row");
    const bar = el("div", "", "bar");
    bar.style.width = `${(value / max) * 100}%`;
    row.append(el("span", label), bar, el("span", format(value)));
    box.append(row);
  });
  return box;
}

async function loadSummary() {
  try {
    const s = await api("/api/summary");
    const millions = (v) => `${(v / 1e6).toFixed(1)}M`;
    [["Revenue (PKR)", millions(s.total)], ["Completed orders", s.orders.toLocaleString()], ["Reviews", s.reviews.toLocaleString()]]
      .forEach(([name, value]) => {
        const group = el("div");
        group.append(el("dt", name), el("dd", value));
        $("totals").append(group);
      });
    $("charts").append(
      chart("Revenue by product", s.charts.products, millions),
      chart("Revenue by month", s.charts.months, millions),
      chart("Reviews by category", s.charts.categories, String),
      chart("Defects per 100 orders", s.charts.defects, String),
    );
  } catch (err) {
    $("totals").textContent = `${err.message}. The dashboard could not load.`;
  }
}

$("form").addEventListener("submit", (e) => { e.preventDefault(); ask($("question").value.trim()); });
EXAMPLES.forEach((text) => {
  const b = el("button", text);
  b.type = "button";
  b.onclick = () => { $("question").value = text; ask(text); };
  $("examples").append(b);
});
loadSummary();

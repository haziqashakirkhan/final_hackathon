# Retail Intelligence Multi-Agent System

Analyses sales and reviews for a Pakistani retailer, answers policy questions with citations and recommends actions.

- **Live app:** ADD_VERCEL_LINK
- **Repository:** ADD_GITHUB_LINK

## Features
- Data cleaning, sales analysis and charts
- Review classification into five categories
- Policy search (RAG) with ChromaDB and source references
- Manager, Data Analyst, Classification, Knowledge and Recommendation agents
- HTML/CSS/JS interface served by FastAPI

## Architecture
    Browser -> FastAPI -> Manager -> Analyst / Classification / Knowledge -> Recommendation

## Results
| Question | Answer |
|---|---|
| Top product by revenue | Cooler (PKR 24,508,150) |
| Most defect complaints | Earbuds (37) |
| Highest defect rate | Earbuds (9.39 per 100 completed orders) |

## Run locally (PowerShell)
    python -m venv .venv
    .\.venv\Scripts\activate
    pip install -r requirements.txt
    $env:GROQ_API_KEY="your_key"
    uvicorn app:app --reload

Open http://127.0.0.1:8000. On macOS/Linux use `source .venv/bin/activate` and `export GROQ_API_KEY=your_key`.

`python make_outputs.py` writes the charts and `classified_reviews.csv` to `outputs/`.

## CI/CD
GitHub Actions runs the tests and builds the outputs on every push. Vercel's Git integration deploys pushes to `main`. The two run independently.

## Deployment
Import the repository in Vercel and set the `GROQ_API_KEY` environment variable. The first policy question is slower because the embedding model is downloaded.

## Assumptions
- 15 exact duplicate orders are removed.
- Revenue = units x price x (1 - discount), Completed orders only.
- Defect rate = defect reviews per 100 completed orders.
- Reviews are classified with keyword rules (25 unique texts).

## Limitations
- `examples.csv` and the dataset README were not supplied.
- The rules may not handle new wording.
- The retrieval cut-off (`MAX_DISTANCE`) needs tuning.

## Screenshots
Add images to `screenshots/` and link them here.

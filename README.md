# Retail Intelligence Multi-Agent System

An AI-powered retail analytics and decision-support platform that transforms transactional data, customer feedback, and business policies into actionable intelligence.

## Overview

The Retail Intelligence Multi-Agent System is designed for a retail organization operating across Pakistan. It integrates data analytics, automated customer feedback classification, Retrieval-Augmented Generation (RAG), and collaborative AI agents into a unified application.

The platform enables business stakeholders to analyze sales performance, identify customer concerns, retrieve relevant company policies, and obtain data-driven recommendations through a natural-language interface.

Rather than relying on isolated analytical tools, the system uses a multi-agent architecture to coordinate specialized capabilities and deliver contextual business insights.

## Key Features

### 1. Sales Analytics and Business Intelligence
- Data preprocessing, cleaning, and exploratory data analysis.
- Identification of top-performing products based on revenue.
- Monthly sales trend analysis.
- Revenue calculations after applying discounts.
- Analysis of completed orders and product performance.
- Generation of analytical charts and reports.

### 2. Customer Feedback Classification
Automated classification of customer reviews into five business-relevant categories:

- Delivery
- Product Defect
- Billing
- Order Fulfillment
- Other

The classification pipeline processes customer feedback and generates structured outputs for further analysis.

### 3. Retrieval-Augmented Generation (RAG)
- Document-based knowledge retrieval using ChromaDB.
- Semantic search over company policy information.
- Context-aware responses to business-related questions.
- Source references to support retrieved information.
- Reduced reliance on unsupported model-generated answers.

### 4. Multi-Agent Architecture

The application uses specialized agents to divide complex business queries into focused tasks.

| Agent | Responsibility |
|---|---|
| Manager Agent | Coordinates requests and delegates tasks |
| Data Analyst Agent | Handles sales analysis and business metrics |
| Classification Agent | Processes and categorizes customer feedback |
| Knowledge Agent | Retrieves relevant information from the policy knowledge base |
| Recommendation Agent | Synthesizes findings into actionable business recommendations |

### 5. Interactive Web Application
- Browser-based interface for interacting with the system.
- Natural-language business queries.
- Analytical summaries and visualizations.
- API endpoints for application functionality.
- FastAPI-powered backend.

## System Architecture

The system follows a modular, agent-oriented architecture in which the FastAPI backend acts as the application entry point and the Manager Agent coordinates specialized processing components.

```text
                  User Interface
                        |
                        v
                  FastAPI Backend
                        |
                        v
                   Manager Agent
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
      Data Analyst  Classification  Knowledge
          Agent        Agent         Agent
          |             |             |
          v             v             v
      Sales Data    Customer       ChromaDB
      Analytics     Reviews        Retrieval
          |             |             |
          +-------------+-------------+
                        |
                        v
               Recommendation Agent
                        |
                        v
               Business Insights
               and Recommendations
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI/LLM Integration | Groq |
| Vector Database | ChromaDB |
| Data Processing | Pandas |
| Data Visualization | Matplotlib |
| Environment Management | Python-dotenv |
| ASGI Server | Uvicorn |
| Frontend | HTML, CSS, JavaScript |
| Testing and Automation | Pytest, GitHub Actions |
| Deployment | Vercel |

## Project Structure

```text
final_hackathon/
│
├── .github/
│   └── workflows/          # CI automation
│
├── data/                   # Input datasets
│
├── outputs/                # Generated reports and results
│
├── src/
│   └── agents/             # Specialized AI agents
│
├── static/                 # Frontend application
│
├── tests/                  # Automated tests
│
├── app.py                  # FastAPI application entry point
├── make_outputs.py         # Analytical output generation
├── requirements.txt        # Python dependencies
├── .python-version         # Python runtime configuration
└── README.md
```

## Installation and Setup

### Prerequisites

- Python installed on your system.
- Git.
- A Groq API key.

### 1. Clone the Repository

```bash
git clone https://github.com/haziqashakirkhan/final_hackathon.git

cd final_hackathon
```

### 2. Create a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Set your Groq API key before starting the application.

**Windows (PowerShell):**

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

**Linux / macOS:**

```bash
export GROQ_API_KEY="your_groq_api_key"
```

Do not commit API keys or other sensitive credentials to the repository.

### 5. Run the Application

```bash
uvicorn app:app --reload
```

Open the following address in your browser:

```text
http://127.0.0.1:8000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the web application |
| GET | `/api/summary` | Returns analytical summaries and chart data |
| POST | `/api/ask` | Processes natural-language business queries through the Manager Agent |

### Example API Request

**Endpoint:** `POST /api/ask`

```json
{
  "question": "Which product has the highest defect rate?"
}
```

The response contains the agent's execution plan and the resulting findings.

## Generating Analytical Outputs

To generate the analytical charts and classified customer review dataset, execute:

```bash
python make_outputs.py
```

Generated files are saved in the `outputs/` directory, including:

- Analytical charts.
- Classified customer reviews (`classified_reviews.csv`).

## Key Analytical Findings

The implemented analysis produced the following findings from the supplied dataset:

| Metric | Finding |
|---|---|
| Highest Revenue Product | Cooler |
| Revenue Generated | PKR 24,508,150 |
| Product with Most Defect Complaints | Earbuds |
| Number of Defect Complaints | 37 |
| Highest Defect Rate | Earbuds |
| Defect Rate | 9.39 per 100 completed orders |

These findings reflect the current dataset and analytical assumptions.

## Data Processing and Analytical Assumptions

- Fifteen exact duplicate orders are removed during preprocessing.
- Revenue is calculated using units, product price, and applicable discounts.
- Only completed orders are included in the revenue calculations.
- Revenue calculation: `Units × Price × (1 − Discount)`.
- Defect rates are calculated as defect reviews per 100 completed orders.
- Customer feedback classification currently uses keyword-based rules across 25 unique review texts.

## Testing and Continuous Integration

The repository includes automated testing and GitHub Actions workflows.

The CI workflow supports:
- Automated test execution.
- Analytical output generation.
- Validation of project functionality during repository updates.

The Vercel deployment integration operates independently of the GitHub Actions workflow.

## Deployment

The application is configured for deployment through Vercel.

To deploy:

1. Import the GitHub repository into Vercel.
2. Configure the required `GROQ_API_KEY` environment variable.
3. Deploy the application using the configured project settings.
4. Verify the application and API endpoints after deployment.

The initial policy-related query may take longer because the embedding model needs to be downloaded and initialized.

## Limitations and Future Improvements

Potential areas for further development include:

- Replacing keyword-based review classification with trained NLP or LLM-based classification.
- Expanding the policy knowledge base and improving document ingestion.
- Optimizing semantic retrieval thresholds and relevance scoring.
- Introducing persistent conversation memory.
- Implementing authentication and role-based access control.
- Adding more advanced predictive analytics and sales forecasting.
- Improving automated evaluation of agent responses.
- Enhancing observability, error handling, and production monitoring.

## Project Objectives

This project demonstrates the practical application of:

- Multi-agent AI system design.
- Large Language Model integration.
- Retrieval-Augmented Generation.
- Vector database integration.
- Data analytics and visualization.
- Natural-language business intelligence.
- Backend API development.
- Automated testing and deployment workflows.

## Repository

GitHub: https://github.com/haziqashakirkhan/final_hackathon

---

**Developed as a Retail Intelligence and Multi-Agent AI Engineering Project.**

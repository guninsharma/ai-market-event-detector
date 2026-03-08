# AI Market Event Detector

An AI-powered financial analytics dashboard that detects abnormal stock market events, correlates them with financial news, and generates automated analyst-style explanations.

The system analyzes historical stock price and volume data to identify unusual market behavior such as price crashes, spikes, and volume shocks. These anomalies are then contextualized with financial news and explained using an LLM-powered market analysis engine.

This project demonstrates a full end-to-end data pipeline combining financial APIs, machine learning, natural language generation, and interactive visualization.

---

# Dashboard Preview

![Dashboard](screenshots/dashboard.png)

![Market Event Information](screenshots/market_event_info.png)

![AI Explanation](screenshots/ai_explanation.png)

[Downloaded PDF Report](screenshots/report_download.png)
---

# Key Features

## Anomaly Detection

Detects unusual stock market activity using Isolation Forest, identifying events such as:

* Price Spikes
* Price Crashes
* Volume Shocks
* Volatility Breakouts

## Interactive Market Dashboard

* Built with Streamlit
* Interactive Plotly charts
* Color-coded anomaly markers
* Hover tooltips showing market metrics

## Financial News Context

* Aggregates financial news from multiple sources
* Primary source: Finnhub
* Backup source: NewsAPI
* Relevance scoring prioritizes ticker-related headlines
* Clickable links to original articles

## AI-Powered Market Analysis

Uses Gemini LLM to generate analyst-style explanations that incorporate:

* Detected anomaly metrics
* Recent financial news
* Market sentiment signals

## Automated Market Reports

Generate downloadable PDF reports containing:

* Detected anomalies
* Relevant news context
* AI-generated explanations

---

# System Architecture

```
Stock Market Data (Alpha Vantage API)
        ↓
Feature Engineering
(Returns, Volume Changes)
        ↓
Anomaly Detection
(Isolation Forest)
        ↓
Anomaly Classification
(Spike / Crash / Volume Shock)
        ↓
Financial News Aggregation
(Finnhub + NewsAPI)
        ↓
News Relevance Scoring
        ↓
AI Explanation Engine
(Gemini LLM)
        ↓
Interactive Dashboard
(Streamlit + Plotly)
        ↓
Downloadable PDF Report
```

---

# Tech Stack

## Programming Language

* Python

## Frontend

* Streamlit
* Plotly

## Machine Learning

* Scikit-learn (Isolation Forest)

## Data Processing

* Pandas
* NumPy

## APIs

* Alpha Vantage – stock market data
* Finnhub – financial news
* NewsAPI – fallback news source

## AI

* Google Gemini API

---
## Model Approach

This project uses Isolation Forest to detect abnormal price movements based on 
daily returns and volume changes.

Isolation Forest was chosen because it performs well for unsupervised anomaly 
detection and does not require labeled market events.

Key features used:
- Daily returns
- Volume change

Future improvements may include comparing additional anomaly detection methods 
such as Local Outlier Factor (LOF) or autoencoder-based models.

---

# Installation

Clone the repository:

```bash
git clone https://github.com/guninsharma/ai-market-event-detector.git
cd ai-market-event-detector
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file or configure the following environment variables:

```
ALPHA_VANTAGE_API_KEY=your_key
NEWS_API_KEY=your_key
FINNHUB_API_KEY=your_key
GEMINI_API_KEY=your_key
```

---

# Running the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

Then open the local URL provided by Streamlit.

---

# Example Workflow

1. Enter a stock ticker (e.g. `AAPL`, `TSLA`, `AMD`)
2. Historical stock data is retrieved from Alpha Vantage
3. Machine learning detects abnormal market behavior
4. Relevant financial news is retrieved and ranked
5. AI generates a market explanation for the detected event
6. Results are displayed in an interactive dashboard
7. A full market report can be downloaded as a PDF

---

# Project Structure

```
ai-market-event-detector
│
├── app.py
├── data_fetch.py
├── feature_engineering.py
├── anomaly_detector.py
├── anomaly_explainer.py
├── news_context.py
├── ai_explainer.py
├── report_generator.py
│
├── requirements.txt
├── README.md
└── screenshots/
        dashboard.png
        chart.png
        report.png
```

---

# Motivation

Financial markets are influenced by a combination of price movements, trading behavior, and real-world events.

This project explores how machine learning and large language models can be combined to automatically detect and explain unusual market activity.

---

# Future Improvements

* More advanced financial NLP for news relevance
* Real-time streaming market data
* Multi-stock anomaly comparison
* Portfolio-level anomaly monitoring

---

# License

This project is intended for educational and research purposes.

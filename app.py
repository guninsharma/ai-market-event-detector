import os
import streamlit as st
import matplotlib.pyplot as plt
import plotly.graph_objects as go

from data_fetch import fetch_stock_data
from feature_engineering import create_features
from anomaly_detector import detect_anomalies
from news_context import get_news
from anomaly_explainer import explain_anomalies
from ai_explainer import generate_ai_explanation
from report_generator import generate_report

ALPHA_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
NEWS_KEY = os.getenv("NEWS_API_KEY")

st.set_page_config(page_title="AI Market Event Detector", layout="wide")
if not ALPHA_KEY:
    st.error("Alpha Vantage API key not found.")
    st.stop()

if not NEWS_KEY:
    st.error("News API key not found.")
    st.stop()

st.title("AI Market Event Detector")

symbol = st.text_input("Enter Stock Symbol (e.g. AAPL, TSLA, NVDA)").upper()

if symbol == "":
    st.warning("Please enter a stock ticker.")
    st.stop()

if st.button("Analyze"):

    st.header(f"Analysis for {symbol}")

    # ---------------------------
    # Fetch + Prepare Data
    # ---------------------------
    df = fetch_stock_data(ALPHA_KEY, symbol)
    df = create_features(df)
    df = detect_anomalies(df)

    anomalies = df[df["anomaly"] == -1]

    # ---------------------------
    # Chart
    # ---------------------------
    st.subheader("Price Chart with Detected Anomalies")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["4. close"],
            mode="lines",
            name="Price"
        )
    )

    explanations = explain_anomalies(df)

    color_map = {
        "Price Spike": "green",
        "Price Crash": "red",
        "Volume Shock": "purple",
        "Volatility Breakout": "orange",
        "Unusual Market Behavior": "yellow"
    }

    for e in explanations:

        row = df.loc[e["date"]]

        fig.add_trace(
            go.Scatter(
                x=[e["date"]],
                y=[row["4. close"]],
                mode="markers",
                marker=dict(
                    color=color_map.get(e["type"], "yellow"),
                    size=12
                ),
                name=e["type"],
                hovertext=(
                    f"Date: {e['date'].date()}<br>"
                    f"Type: {e['type']}<br>"
                    f"Return: {e['return']}%<br>"
                    f"Volume Change: {e['volume_change']}%"
                ),
                hoverinfo="text"
            )
        )

    fig.update_layout(
        title=f"{symbol} Price Chart with Detected Anomalies",
        xaxis_title="Date",
        yaxis_title="Price",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------------------
    # Detected Events Table
    # ---------------------------
    st.subheader("Detected Events")
    st.write(anomalies.tail())

    # ---------------------------
    # News Context
    # ---------------------------
    st.subheader("Market News Context")

    if not anomalies.empty:
        anomaly_date = anomalies.index[-1]
    else:
        anomaly_date = df.index[-1]

    headlines = get_news(symbol, NEWS_KEY, ALPHA_KEY, anomaly_date)

    keywords = ["stock", "earnings", "analyst", "market", "revenue", "forecast"]

    scored_news = []

    for item in headlines:

        if isinstance(item, tuple):
            title, url = item
        else:
            title = item
            url = None

        title_lower = title.lower()
        score = 0

        if symbol.lower() in title_lower:
            score += 3

        if any(k in title_lower for k in keywords):
            score += 1

        if score > 0:
            scored_news.append((score, title, url))

    scored_news.sort(reverse=True)

    filtered_news = [(title, url) for score, title, url in scored_news[:5]]

    for title, url in filtered_news:
        st.markdown(f"• [{title}]({url})")

    # ---------------------------
    # Feature-based Explanation
    # ---------------------------
    st.subheader("Most Significant Market Events")

    for e in explanations[-3:]:
        st.write(
            f"{e['date']} | {e['type']} | Return: {e['return']}% | Volume Change: {e['volume_change']}%"
        )

    # ---------------------------
    # LLM AI Explanation
    # ---------------------------
    st.subheader("AI Explanation of Market Events")

    ai_summary = generate_ai_explanation(symbol, anomalies, filtered_news)

    st.write(ai_summary)

    report = generate_report(symbol, anomalies, filtered_news, ai_summary)

    st.download_button(
        label="Download Full Report (PDF)",
        data=report,
        file_name=f"{symbol}_market_report.pdf",
        mime="application/pdf"
    )
import os
import requests
from datetime import datetime, timedelta


def get_company_name(symbol, alpha_key):
    """Fetch company name using Alpha Vantage"""

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "OVERVIEW",
        "symbol": symbol,
        "apikey": alpha_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "Name" in data:
        name = data["Name"].lower()
        return name.split()[0]

    return ""


def get_news(symbol, news_key, alpha_key, anomaly_date):

    # Convert anomaly date
    anomaly_date = datetime.strptime(str(anomaly_date)[:10], "%Y-%m-%d")

    start_window = anomaly_date - timedelta(days=2)
    end_window = anomaly_date + timedelta(days=2)

    # ------------------------
    # try finnhub first
    # ------------------------

    finnhub_key = os.getenv("FINNHUB_API_KEY")

    if finnhub_key:

        url = "https://finnhub.io/api/v1/company-news"

        params = {
            "symbol": symbol,
            "from": start_window.strftime("%Y-%m-%d"),
            "to": end_window.strftime("%Y-%m-%d"),
            "token": finnhub_key
        }

        response = requests.get(url, params=params)
        data = response.json()

        headlines = []

        for article in data:

            title = article.get("headline")

            if not title:
                continue

            if not title.isascii():
                continue

            headlines.append(title)

        if len(headlines) >= 3:
            return headlines[:5]

    # ------------------------
    # fallback to newsapi if empty
    # ------------------------

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": symbol,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 15,
        "apiKey": news_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    company_name = get_company_name(symbol, alpha_key)

    keywords = [
        symbol.lower(),
        "stock",
        "shares",
        "earnings",
        "analyst",
        "revenue",
        "forecast",
        "downgrade",
        "upgrade"
]

    company_terms = [symbol.lower()]

    if company_name:
        company_terms.append(company_name)

    filtered = []

    if "articles" in data:

        for article in data["articles"]:

            title = article.get("title")
            published = article.get("publishedAt")

            if not title or not published:
                continue

            if not title.isascii():
                continue

            article_date = datetime.strptime(published[:10], "%Y-%m-%d")

            if not (start_window <= article_date <= end_window):
                continue

            title_lower = title.lower()

            if (
                any(term in title_lower for term in company_terms)
                and any(k in title_lower for k in keywords)
            ):
                filtered.append((title, article.get("url")))

    if len(filtered) < 3:

        for article in data["articles"]:

            title = article.get("title")

            if not title:
                continue

            if not title.isascii():
                continue

            title_lower = title.lower()

            if any(term in title_lower for term in company_terms):

                if title not in filtered:
                    filtered.append(title)

    return filtered[:5]
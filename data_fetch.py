import requests
import pandas as pd

def fetch_stock_data(api_key, symbol):

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": api_key,
        "outputsize": "compact"
    }

    response = requests.get(url, params=params)
    data = response.json()

    time_series = data["Time Series (Daily)"]

    df = pd.DataFrame.from_dict(time_series, orient="index")
    df = df.astype(float)

    df.index = pd.to_datetime(df.index)
    df = df.sort_index()

    return df
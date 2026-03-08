import pandas as pd

def create_features(df):

    df["return"] = df["4. close"].pct_change()

    df["volatility"] = df["return"].rolling(7).std()

    df["volume_change"] = df["5. volume"].pct_change()

    df = df.dropna()

    return df
from sklearn.ensemble import IsolationForest

def detect_anomalies(df):

    features = df[["return", "volatility", "volume_change"]]

    model = IsolationForest(contamination=0.02, random_state=42)

    df["anomaly"] = model.fit_predict(features)

    return df
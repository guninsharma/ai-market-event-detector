def explain_anomalies(df):

    explanations = []

    anomalies = df[df["anomaly"] == -1]

    for i in anomalies.index:

        row = df.loc[i]

        anomaly_type = "Unusual Market Behavior"

        if row["return"] > 0.05:
            anomaly_type = "Price Spike"

        elif row["return"] < -0.05:
            anomaly_type = "Price Crash"

        elif row["volume_change"] > 1.0:
            anomaly_type = "Volume Shock"

        elif abs(row["return"]) > 0.08:
            anomaly_type = "Volatility Breakout"

        explanations.append(
            {
                "date": i,
                "type": anomaly_type,
                "return": round(row["return"] * 100, 2),
                "volume_change": round(row["volume_change"] * 100, 2)
            }
        )

    return explanations
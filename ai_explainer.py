import os
import google.generativeai as genai

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_ai_explanation(symbol, anomalies, news):

    if len(anomalies) == 0:
        return "No significant anomalies were detected."

    event = anomalies.iloc[-1]
    event_date = anomalies.index[-1]

    news_context = "\n".join(
        [n[0] if isinstance(n, tuple) else n for n in news[:5]]
    )

    prompt = f"""
You are a financial market analyst.

A stock anomaly detection system detected unusual behavior.

Stock: {symbol}
Event Date: {event_date.date()}

Market Metrics:
Daily return: {round(event['return']*100,2)}%
Volume change: {round(event['volume_change']*100,2)}%

Recent related news headlines:
{news_context}

Explain what might be happening in the market around the given date.



RULES:
- Write ONLY in English.
- DO NOT quote headlines directly.
- Summarize the likely cause based on the news.
- Keep the explanation clear and professional.
- Limit response to 3-4 sentences.
- Focus on market sentiment, investor reaction, or financial implications.

Focus only on the most important insight. Remember to keep it concise and relevant to the detected anomaly. make sure it is analytical and data-driven, not generic.
You can mention potential reasons for the anomaly based on the metrics and news, but avoid speculation. These explanations are being curated for a professional 
dashboard used by investors and analysts, so they should be insightful and actionable, not vague or overly broad. 
"""

    response = model.generate_content(prompt)

    return response.text
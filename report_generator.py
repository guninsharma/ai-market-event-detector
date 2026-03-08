from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
import io


def generate_report(symbol, anomalies, news, ai_summary):

    buffer = io.BytesIO()

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph(f"<b>AI Market Event Detector Report</b>", styles['Title']))
    elements.append(Spacer(1,20))

    elements.append(Paragraph(f"<b>Stock:</b> {symbol}", styles['Normal']))
    elements.append(Spacer(1,20))

    elements.append(Paragraph("<b>Detected Market Events</b>", styles['Heading2']))
    elements.append(Spacer(1,10))

    for index, row in anomalies.iterrows():

        elements.append(
            Paragraph(
                f"Date: {index.date()} | Return: {round(row['return']*100,2)}% | Volume Change: {round(row['volume_change']*100,2)}%",
                styles['Normal']
            )
        )

    elements.append(Spacer(1,20))

    elements.append(Paragraph("<b>Market News Context</b>", styles['Heading2']))
    elements.append(Spacer(1,10))

    for n in news:
        elements.append(Paragraph(f"• {n}", styles['Normal']))

    elements.append(Spacer(1,20))

    elements.append(Paragraph("<b>AI Explanation</b>", styles['Heading2']))
    elements.append(Spacer(1,10))

    elements.append(Paragraph(ai_summary, styles['Normal']))

    doc = SimpleDocTemplate(buffer, pagesize=letter)
    doc.build(elements)

    buffer.seek(0)

    return buffer
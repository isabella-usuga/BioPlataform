"""Utilities for exporting DataFrames to CSV and PDF formats."""
import io
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle


def to_csv(df):
    """Convert a DataFrame to CSV bytes."""
    return io.BytesIO(df.to_csv(index=False).encode('utf-8')).getvalue()


def to_pdf(df, title="Reporte"):
    """Convert a DataFrame to a PDF file and return its bytes."""
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=letter)

    header = Table([[title]], colWidths=[500])
    data = [list(df.columns)] + df.astype(str).values.tolist()

    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a5276')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
    ]))

    doc.build([header, table])
    buf.seek(0)
    return buf.getvalue()

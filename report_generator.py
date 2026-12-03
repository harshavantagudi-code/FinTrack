
import io
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_csv_report(expenses):
    """Generate a downloadable CSV report."""

    df = expenses.copy()

    output = io.BytesIO()

    df.to_csv(
        output,
        index=False,
        encoding="utf-8-sig"
    )

    output.seek(0)
    return output.getvalue()


def generate_pdf_report(expenses, monthly_income=0, monthly_budget=0):
    """Generate a downloadable PDF expense report."""

    df = expenses.copy()

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        ).dt.strftime("%Y-%m-%d")

    if "Amount" in df.columns:
        df["Amount"] = pd.to_numeric(
            df["Amount"],
            errors="coerce"
        ).fillna(0)

    total_expenses = (
        float(df["Amount"].sum())
        if "Amount" in df.columns
        else 0.0
    )

    savings = float(monthly_income) - total_expenses

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#14213d"),
        fontSize=22,
        spaceAfter=12
    )

    normal_style = styles["Normal"]

    story = []

    story.append(
        Paragraph("FinTrack Financial Report", title_style)
    )

    story.append(
        Paragraph(
            "Personal Expense Tracker and Financial Analytics",
            ParagraphStyle(
                "Subtitle",
                parent=normal_style,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#64748b")
            )
        )
    )

    story.append(Spacer(1, 18))

    story.append(
        Paragraph(
            f"<b>Total Transactions:</b> {len(df)}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Total Expenses:</b> Rs. {total_expenses:,.2f}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Monthly Income:</b> Rs. {float(monthly_income):,.2f}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Monthly Budget:</b> Rs. {float(monthly_budget):,.2f}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Income minus recorded expenses:</b> Rs. {savings:,.2f}",
            normal_style
        )
    )

    story.append(Spacer(1, 18))

    story.append(
        Paragraph("Transaction Details", styles["Heading2"])
    )

    columns = [
        "Transaction_ID",
        "Date",
        "Amount",
        "Category",
        "Description",
        "Payment_Method"
    ]

    available_columns = [
        column for column in columns
        if column in df.columns
    ]

    table_data = [[
        Paragraph(f"<b>{column.replace('_', ' ')}</b>", normal_style)
        for column in available_columns
    ]]

    for _, row in df.iterrows():

        row_data = []

        for column in available_columns:

            value = row[column]

            if column == "Amount":
                value = f"Rs. {float(value):,.2f}"

            if pd.isna(value):
                value = ""

            row_data.append(
                Paragraph(
                    str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"),
                    ParagraphStyle(
                        "Cell",
                        parent=normal_style,
                        fontSize=7,
                        leading=9
                    )
                )
            )

        table_data.append(row_data)

    if len(table_data) == 1:
        table_data.append([
            Paragraph("No transactions available.", normal_style)
        ] + [
            "" for _ in range(max(0, len(available_columns) - 1))
        ])

    column_widths = []

    width_map = {
        "Transaction_ID": 30 * mm,
        "Date": 25 * mm,
        "Amount": 25 * mm,
        "Category": 30 * mm,
        "Description": 85 * mm,
        "Payment_Method": 35 * mm
    }

    for column in available_columns:
        column_widths.append(width_map.get(column, 30 * mm))

    transaction_table = Table(
        table_data,
        colWidths=column_widths,
        repeatRows=1
    )

    transaction_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#17243a")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.4,
                colors.HexColor("#cbd5e1")
            ),
            (
                "BACKGROUND",
                (0, 1),
                (-1, -1),
                colors.HexColor("#f8fafc")
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            ),
            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                5
            ),
            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                5
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                6
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                6
            )
        ])
    )

    story.append(transaction_table)

    document.build(story)

    buffer.seek(0)
    return buffer.getvalue()

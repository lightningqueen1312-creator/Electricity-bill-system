import os

from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)


def generate_bill_pdf(bill):
    """
    Generate a PDF for a bill and return the file path.
    """

    output_folder = "generated_bills"

    os.makedirs(output_folder, exist_ok=True)

    pdf_path = os.path.join(
        output_folder,
        f"{bill.bill_number}.pdf"
    )

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=(8.27 * inch, 11.69 * inch)
    )

    styles = getSampleStyleSheet()

    elements = []

    # -----------------------------
    # Title
    # -----------------------------

    elements.append(
        Paragraph(
            "<b><font size=18>"
            "Electricity Bill Invoice"
            "</font></b>",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    # -----------------------------
    # Bill Details
    # -----------------------------

    data = [

        ["Bill Number", bill.bill_number],

        ["Customer Name", bill.customer_name],

        ["Customer ID", bill.customer_id],

        ["Previous Reading", f"{bill.previous_reading:.2f}"],

        ["Current Reading", f"{bill.current_reading:.2f}"],

        ["Units Consumed", f"{bill.units:.2f}"],

        ["Cost Per Unit", f"₹ {bill.cost_per_unit:.2f}"],

        ["Energy Charge", f"₹ {bill.energy_charge:.2f}"],

        ["Fixed Charge", f"₹ {bill.fixed_charge:.2f}"],

        ["Electricity Duty", f"₹ {bill.electricity_duty:.2f}"],

        ["GST", f"₹ {bill.gst:.2f}"],

        ["Total Amount", f"₹ {bill.total_amount:.2f}"],

        [
            "Generated Date",
            bill.generated_date.strftime(
                "%d-%m-%Y %I:%M %p"
            )
        ]

    ]

    table = Table(
        data,
        colWidths=[220, 220]
    )

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),

            ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),

            ("GRID", (0, 0), (-1, -1), 1, colors.black),

            ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

            ("FONTSIZE", (0, 0), (-1, -1), 11)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 30))

    elements.append(

        Paragraph(

            "<b>Thank you for using our Electricity Billing Management System.</b>",

            styles["Heading3"]

        )

    )

    doc.build(elements)

    return pdf_path
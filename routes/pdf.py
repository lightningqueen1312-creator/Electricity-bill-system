from flask import (
    Blueprint,
    send_file,
    abort
)

from models import db, Bill
from utils.pdf_generator import generate_bill_pdf

pdf_bp = Blueprint("pdf", __name__)


# ----------------------------------
# Download Bill PDF
# ----------------------------------
@pdf_bp.route("/download/<int:bill_id>")
def download_pdf(bill_id):

    bill = db.session.get(Bill, bill_id)

    if bill is None:
        abort(404)

    pdf_path = generate_bill_pdf(bill)

    return send_file(
        pdf_path,
        as_attachment=True
    )
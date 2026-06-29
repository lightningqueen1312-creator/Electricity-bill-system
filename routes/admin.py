from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    session,
    send_file
)

import pandas as pd

from models import db, Bill

admin_bp = Blueprint("admin", __name__)


# ----------------------------------
# Admin Panel
# ----------------------------------
@admin_bp.route("/admin")
def admin_panel():

    if not session.get("admin"):

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    bills = Bill.query.order_by(
        Bill.generated_date.desc()
    ).all()

    return render_template(
        "admin.html",
        bills=bills
    )


# ----------------------------------
# Delete Bill
# ----------------------------------
@admin_bp.route("/delete/<int:bill_id>")
def delete_bill(bill_id):

    if not session.get("admin"):

        flash(
            "Unauthorized Access",
            "danger"
        )

        return redirect(
            url_for("auth.login")
        )

    bill = Bill.query.get_or_404(bill_id)

    db.session.delete(bill)

    db.session.commit()

    flash(
        "Bill deleted successfully.",
        "success"
    )

    return redirect(
        url_for("admin.admin_panel")
    )


# ----------------------------------
# Export CSV
# ----------------------------------
@admin_bp.route("/export")
def export_csv():

    if not session.get("admin"):

        flash(
            "Unauthorized Access",
            "danger"
        )

        return redirect(
            url_for("auth.login")
        )

    bills = Bill.query.all()

    data = [bill.to_dict() for bill in bills]

    df = pd.DataFrame(data)

    file_name = "electricity_bills.csv"

    df.to_csv(file_name, index=False)

    return send_file(
        file_name,
        as_attachment=True
    )
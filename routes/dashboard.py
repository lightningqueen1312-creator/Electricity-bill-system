from flask import (
    Blueprint,
    render_template
)

from sqlalchemy import func

from models import db, Bill

dashboard_bp = Blueprint("dashboard", __name__)


# -----------------------------
# Dashboard
# -----------------------------
@dashboard_bp.route("/dashboard")
def dashboard():

    # Total number of bills
    total_bills = Bill.query.count()

    # Total revenue
    total_revenue = db.session.query(
        func.sum(Bill.total_amount)
    ).scalar() or 0

    # Average units consumed
    average_units = db.session.query(
        func.avg(Bill.units)
    ).scalar() or 0

    # Highest bill amount
    highest_bill = db.session.query(
        func.max(Bill.total_amount)
    ).scalar() or 0

    # Lowest bill amount
    lowest_bill = db.session.query(
        func.min(Bill.total_amount)
    ).scalar() or 0

    return render_template(
        "dashboard.html",
        total_bills=total_bills,
        total_revenue=round(total_revenue, 2),
        average_units=round(average_units, 2),
        highest_bill=round(highest_bill, 2),
        lowest_bill=round(lowest_bill, 2)
    )
from flask import (
    Blueprint,
    render_template,
    request
)

from models import Bill

history_bp = Blueprint("history", __name__)


# -----------------------------
# Bill History
# -----------------------------
@history_bp.route("/history")
def history():

    # Get search text from URL
    search = request.args.get("search", "").strip()

    if search:

        bills = Bill.query.filter(
            (Bill.customer_name.ilike(f"%{search}%")) |
            (Bill.customer_id.ilike(f"%{search}%"))
        ).order_by(
            Bill.generated_date.desc()
        ).all()

    else:

        bills = Bill.query.order_by(
            Bill.generated_date.desc()
        ).all()

    return render_template(
        "history.html",
        bills=bills,
        search=search
    )
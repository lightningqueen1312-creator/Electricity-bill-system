from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from models import db, Bill
from config import Config

home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def index():
    return render_template("index.html")


@home_bp.route("/calculate", methods=["POST"])
def calculate():

    try:

        customer_name = request.form["customer_name"].strip()
        customer_id = request.form["customer_id"].strip()

        previous = float(request.form["previous_reading"])
        current = float(request.form["current_reading"])
        cost = float(request.form["cost_per_unit"])

        if previous < 0 or current < 0 or cost < 0:
            flash("Negative values are not allowed.", "danger")
            return redirect(url_for("home.index"))

        if current < previous:
            flash(
                "Current reading cannot be less than previous reading.",
                "danger"
            )
            return redirect(url_for("home.index"))

        units = current - previous

        energy_charge = units * cost

        fixed_charge = Config.FIXED_CHARGE

        electricity_duty = (
            energy_charge *
            Config.ELECTRICITY_DUTY_PERCENT / 100
        )

        gst = (
            (
                energy_charge +
                fixed_charge +
                electricity_duty
            ) *
            Config.GST_PERCENT / 100
        )

        total = (
            energy_charge +
            fixed_charge +
            electricity_duty +
            gst
        )

        bill = Bill(
            bill_number=Bill.generate_bill_number(),
            customer_name=customer_name,
            customer_id=customer_id,
            previous_reading=previous,
            current_reading=current,
            units=units,
            cost_per_unit=cost,
            energy_charge=energy_charge,
            fixed_charge=fixed_charge,
            electricity_duty=electricity_duty,
            gst=gst,
            total_amount=total
        )

        db.session.add(bill)
        db.session.commit()

        return render_template(
            "result.html",
            bill=bill
        )

    except Exception as e:

        db.session.rollback()

        flash(str(e), "danger")

        return redirect(url_for("home.index"))
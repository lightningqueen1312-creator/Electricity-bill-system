from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Bill(db.Model):
    __tablename__ = "bills"

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # Bill Number
    bill_number = db.Column(
        db.String(20),
        unique=True,
        nullable=False
    )

    # Customer Information
    customer_name = db.Column(
        db.String(100),
        nullable=False
    )

    customer_id = db.Column(
        db.String(50),
        nullable=False
    )

    # Meter Readings
    previous_reading = db.Column(
        db.Float,
        nullable=False
    )

    current_reading = db.Column(
        db.Float,
        nullable=False
    )

    # Calculation
    units = db.Column(
        db.Float,
        nullable=False
    )

    cost_per_unit = db.Column(
        db.Float,
        nullable=False
    )

    energy_charge = db.Column(
        db.Float,
        nullable=False
    )

    fixed_charge = db.Column(
        db.Float,
        nullable=False
    )

    electricity_duty = db.Column(
        db.Float,
        nullable=False
    )

    gst = db.Column(
        db.Float,
        nullable=False
    )

    total_amount = db.Column(
        db.Float,
        nullable=False
    )

    # Future Ready
    payment_status = db.Column(
        db.String(20),
        default="Pending"
    )

    # Date
    generated_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Bill {self.bill_number}>"

    @staticmethod
    def generate_bill_number():
        """
        Generate bill numbers like:
        EB-2026-000001
        """

        year = datetime.now().year

        last_bill = Bill.query.order_by(Bill.id.desc()).first()

        if last_bill:
            next_id = last_bill.id + 1
        else:
            next_id = 1

        return f"EB-{year}-{next_id:06d}"

    def to_dict(self):
        """
        Convert model to dictionary.
        Useful for CSV export and APIs.
        """

        return {
            "Bill Number": self.bill_number,
            "Customer Name": self.customer_name,
            "Customer ID": self.customer_id,
            "Previous Reading": self.previous_reading,
            "Current Reading": self.current_reading,
            "Units": self.units,
            "Cost Per Unit": self.cost_per_unit,
            "Energy Charge": self.energy_charge,
            "Fixed Charge": self.fixed_charge,
            "Electricity Duty": self.electricity_duty,
            "GST": self.gst,
            "Total Amount": self.total_amount,
            "Payment Status": self.payment_status,
            "Generated Date": self.generated_date.strftime("%d-%m-%Y %H:%M:%S")
        }
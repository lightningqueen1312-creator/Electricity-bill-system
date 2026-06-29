 Electricity Billing Management System

A full-stack web application built using **Flask, SQLite, HTML, CSS, and JavaScript** to calculate, manage, and track electricity bills with PDF generation and admin dashboard features.



 Features

 User Features
- Electricity bill calculator
- Real-time bill calculation
- View bill results
- Download bill as PDF
- Responsive UI (mobile-friendly)

 Admin Features
- Secure admin login
- View all generated bills
- Delete bills
- Export bills to CSV
- Dashboard with analytics:
  - Total bills
  - Total revenue
  - Average units
  - Highest & lowest bill

 Bill System
- Units calculation
- Energy charge calculation
- Fixed charge
- Electricity duty (5%)
- GST (18%)
- Total bill generation



 Tech Stack

 Frontend:
- HTML5
- CSS3
- JavaScript

 Backend:
- Python Flask

 Database:
- SQLite (Flask-SQLAlchemy)

 Libraries:
- pandas
- reportlab
- Flask-Session



 Project Structure
 Electricity-Billing-Management-System/
│
├── app.py
├── config.py
├── models.py
├── requirements.txt
├── README.md
│
├── routes/
│ ├── home.py
│ ├── auth.py
│ ├── admin.py
│ ├── dashboard.py
│ ├── history.py
│ └── pdf.py
│
├── templates/
│ ├── index.html
│ ├── result.html
│ ├── history.html
│ ├── dashboard.html
│ ├── login.html
│ ├── admin.html
│ ├── 404.html
│ └── 500.html
│
├── static/
│ ├── css/
│ ├── js/
│ └── images/
│
├── utils/
│ └── pdf_generator.py
│
└── generated_bills/

1. Installation Guide

 Clone Repository

git clone https://github.com/your-username/electricity-bill-system.git
cd electricity-bill-system

2.Create Virtual Environment

python -m venv venv
venv\Scripts\activate   

3. Install Dependencies

pip install -r requirements.txt

4. Run Application

python app.py

5. Open Browser

http://127.0.0.1:5000/

6. Admin Login

Username: admin
Password: admin123v

Electricity Bill Formula

Units = Current Reading - Previous Reading

Energy Charge = Units × Cost per Unit

Fixed Charge = ₹100

Electricity Duty = 5% of Energy Charge

GST = 18% of (Energy Charge + Fixed Charge + Duty)

Total Bill = Sum of all charges

Author

Krithika S


# CureNet — Healthcare Management System

**CureNet** is an all-in-one web-based healthcare platform where patients can book doctor appointments, manage medical records, and order medicines online, while administrators can manage hospitals, doctors, and pharmacy inventory.

---

## Screenshots

### Home & Services
![CureNet Home Page](docs/images/home.png)

### Online Pharmacy & Medicine Store
Browse medicines with live stock indicators, search/filter/sort controls, quantity steppers, and instant cart/buy actions.
![CureNet Pharmacy Store](docs/images/pharmacy.png)

### Delivery & Payment Checkout
Multi-step checkout with delivery address pre-fill, payment method options (Cash on Delivery, UPI, Card, Net Banking), and live order summary.
![CureNet Pharmacy Checkout](docs/images/checkout.png)

### Order Tracking & Management
Track order statuses, inspect order details, filter by status, or cancel pending/confirmed orders with automatic stock restoration.
![CureNet My Medicine Orders](docs/images/orders.png)

---

## Key Features

- **Patient Portal & Authentication:** Secure signup, login, profile, and health record management powered by a Flask JWT API + Django web frontend.
- **Hospitals & Doctor Booking:** Explore partner hospitals, view specialist profiles & fees, and book, reschedule, or cancel appointments.
- **Online Medicine Store:**
  - Search by name or description, filter by stock availability, and sort by price or stock.
  - Interactive cart with quantity updates and stock validation.
  - Full checkout flow with delivery details, multiple payment options, and itemized order receipts.
  - Order history dashboard with status tracking and order cancellation (which automatically restores stock).
- **Admin Management:** Add and manage hospitals, doctors, appointments, and medicines through Django Admin (`/admin/`) or staff controls on the dashboard.

---

## Tech Stack

- **Web Frontend & Core App:** Python, Django, Bootstrap 5, FontAwesome 6
- **Auth & REST API Service:** Flask, Flask-RESTful, Flask-JWT-Extended, Flask-SQLAlchemy
- **Database:** SQLite (local development)

---

## How to Run Locally

CureNet uses **two servers** that run together:
1. **Flask API** on `http://127.0.0.1:5000` (handles user signup/login & JWT authentication)
2. **Django Web App** on `http://127.0.0.1:8000` (main web interface)

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd G33_HealthCareManagementSystem_Repo-main
```

### 2. Start the Flask Auth/API Server (Terminal 1)

**Windows (PowerShell):**
```powershell
cd HealthCare_flask\HealthCare
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r ..\requirements.txt
python app.py
```

**macOS / Linux:**
```bash
cd HealthCare_flask/HealthCare
python3 -m venv venv
source venv/bin/activate
pip install -r ../requirements.txt
python app.py
```

### 3. Start the Django Web Server (Terminal 2)

**Windows (PowerShell):**
```powershell
cd HealthCare_django
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

**macOS / Linux:**
```bash
cd HealthCare_django
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 4. Open the App
Visit **http://127.0.0.1:8000/** in your browser.

---

## Admin Setup (Adding Hospitals, Doctors & Medicines)

1. Create a Django admin account from `HealthCare_django/`:
   ```bash
   python manage.py createsuperuser
   ```
2. Open **http://127.0.0.1:8000/admin/** and sign in with that account.
3. Add **Hospitals**, **Doctors**, and **Medicines** directly from the admin panel.

*(Note: Regular user logins at `/accounts/login/` authenticate through the Flask API, so sign up a patient account at `/accounts/signup/` first.)*

---

## Running Tests

From `HealthCare_django/`:
```bash
python manage.py test healthcare
```

---

## Project Structure

```text
├── HealthCare_django/          # Main Django web application
│   ├── accounts/               # Authentication, profiles & Flask API integration
│   ├── curenet/                # Django project settings & root URLs
│   ├── healthcare/             # Hospitals, doctors, appointments, pharmacy & orders
│   ├── templates/              # Bootstrap 5 HTML templates
│   ├── manage.py
│   └── requirements.txt
├── HealthCare_flask/           # Flask authentication & REST API service
│   ├── HealthCare/
│   │   ├── app.py
│   │   ├── models.py
│   │   └── resource/
│   └── requirements.txt
├── docs/images/                # README screenshots
├── .gitignore
└── README.md
```

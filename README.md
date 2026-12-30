# RENTIGO
### Vehicle Rental Management System

A modern web-based vehicle rental platform designed to simplify vehicle discovery, booking, and management.

**Built With:** Python | Flask | SQLite | HTML5 | CSS3 | JavaScript

---

## Overview

Rentigo is a web-based vehicle rental management system developed using Python Flask.

It allows users to browse available vehicles, explore vehicle details, and submit booking requests. The platform also provides an administrative dashboard to manage vehicles and customer bookings.

## Key Features

### User Module
- User Registration and Login
- Browse Available Vehicles
- View Vehicle Details
- Submit Rental Booking Requests
- View Personal Booking History
- Secure Password Hashing

### Admin Module
- Admin Dashboard
- Add New Vehicles
- Update Vehicle Information
- Delete Vehicle Listings
- View Customer Bookings
- Approve or Reject Booking Requests

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Frontend | HTML5, CSS3 |
| Scripting | JavaScript |
| Security | Werkzeug Password Hashing |

## Project Structure

```text
Rentigo/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── templates/
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/vaibhavgotpagar/Rentigo.git
```

**2. Navigate to the project**

```bash
cd Rentigo
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the environment**

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Start the application**

```bash
python app.py
```

Open your browser and visit:

`http://127.0.0.1:5000`

## Application Workflow

1. User creates an account or logs in.
2. User explores available vehicles.
3. User selects a vehicle and submits a booking request.
4. Admin reviews the booking request.
5. Admin approves or rejects the request.

## Future Improvements

- Online Payment Integration
- Advanced Vehicle Search and Filters
- Vehicle Availability Calendar
- Customer Reviews and Ratings
- Email Notifications
- Improved Mobile Responsiveness

## Developer

**Vaibhav Gotpagar**

GitHub: [vaibhavgotpagar](https://github.com/vaibhavgotpagar)

Project: [Rentigo Repository](https://github.com/vaibhavgotpagar/Rentigo)

---

**RENTIGO — Making Vehicle Rentals Simpler.**

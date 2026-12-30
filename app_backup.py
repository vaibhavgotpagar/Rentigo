from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date

app = Flask(__name__)

app.config["SECRET_KEY"] = "rentigo-development-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///rentigo.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default="customer")


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    vehicle_name = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    status = db.Column(db.String(20), default="Pending", nullable=False)
    user = db.relationship('User', backref='bookings')


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password:
            flash("Please fill all required fields!")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match!")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters!")
            return redirect(url_for("register"))

        if User.query.filter_by(email=email).first():
            flash("Email already registered!")
            return redirect(url_for("register"))

        new_user = User(
            name=name,
            email=email,
            password=generate_password_hash(password)
        )
        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please login.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session.clear()
            session["user_id"] = user.id
            session["user_name"] = user.name
            session["user_role"] = user.role
            flash("Login successful! Welcome to Rentigo.")
            return redirect(url_for("home"))

        flash("Invalid email or password!")
        return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out successfully.")
    return redirect(url_for("home"))


@app.route("/book/<vehicle_name>", methods=["GET", "POST"])
def book_vehicle(vehicle_name):
    if not session.get("user_id"):
        flash("Please login before booking a vehicle.")
        return redirect(url_for("login"))

    allowed_vehicles = {
        "Premium Sedan",
        "Adventure Bike",
        "City Scooter"
    }

    if vehicle_name not in allowed_vehicles:
        flash("Vehicle not found.")
        return redirect(url_for("home"))

    if request.method == "POST":
        try:
            start_date = date.fromisoformat(request.form.get("start_date", ""))
            end_date = date.fromisoformat(request.form.get("end_date", ""))

            if start_date < date.today():
                flash("Pickup date cannot be in the past.")
                return redirect(url_for("book_vehicle", vehicle_name=vehicle_name))

            if end_date < start_date:
                flash("Return date must be after or equal to pickup date.")
                return redirect(url_for("book_vehicle", vehicle_name=vehicle_name))

            booking = Booking(
                user_id=session["user_id"],
                vehicle_name=vehicle_name,
                start_date=start_date,
                end_date=end_date
            )

            db.session.add(booking)
            db.session.commit()

            flash("Booking request submitted successfully!")
            return redirect(url_for("home"))

        except (ValueError, TypeError):
            flash("Please select valid pickup and return dates.")
            return redirect(url_for("book_vehicle", vehicle_name=vehicle_name))

    return render_template("booking.html", vehicle_name=vehicle_name, today=date.today().isoformat())


with app.app_context():
    db.create_all()


@app.route("/my-bookings")
def my_bookings():
    if not session.get("user_id"):
        flash("Please login to view your bookings.")
        return redirect(url_for("login"))

    bookings = Booking.query.filter_by(
        user_id=session["user_id"]
    ).order_by(Booking.created_at.desc()).all()

    return render_template("my_bookings.html", bookings=bookings)








@app.route("/admin")
def admin_dashboard():
    if not session.get("user_id") or session.get("user_role") != "admin":
        flash("Admin access required!")
        return redirect(url_for("login"))

    users = User.query.order_by(User.id.desc()).all()
    bookings = Booking.query.order_by(Booking.created_at.desc()).all()

    return render_template(
        "admin.html",
        users=users,
        bookings=bookings
    )


@app.route("/admin/booking/<int:booking_id>/<action>", methods=["POST"])
def update_booking(booking_id, action):
    if not session.get("user_id") or session.get("user_role") != "admin":
        flash("Admin access required!")
        return redirect(url_for("login"))

    booking = db.session.get(Booking, booking_id)

    if not booking:
        flash("Booking not found!")
    elif action == "approve":
        booking.status = "Approved"
        db.session.commit()
        flash("Booking approved successfully!")
    elif action == "reject":
        booking.status = "Rejected"
        db.session.commit()
        flash("Booking rejected successfully!")
    else:
        flash("Invalid action!")

    return redirect(url_for("admin_dashboard"))


@app.route("/cancel-booking/<int:booking_id>", methods=["POST"])
def cancel_booking(booking_id):
    if not session.get("user_id"):
        flash("Please login first!")
        return redirect(url_for("login"))

    booking = Booking.query.filter_by(
        id=booking_id,
        user_id=session["user_id"]
    ).first()

    if not booking:
        flash("Booking not found!")
    elif booking.status == "Pending":
        booking.status = "Cancelled"
        db.session.commit()
        flash("Booking cancelled successfully!")
    else:
        flash("Only Pending bookings can be cancelled!")

    return redirect(url_for("my_bookings"))

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)





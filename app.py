
import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "joymasters-development-secret"
)

COMPANY = {
    "name": "Joymaster's Cleaning Company",
    "tagline": "A Clean Space. A Better Place.",
    "location": "Meru, Kenya",
    "phone": "0758491046",
    "phone_alt": "0108601017",
    "whatsapp": "254758491046",
    "email": "",
}

SERVICES = [
    {
        "name": "General Cleaning",
        "description": "Professional everyday cleaning for homes and business premises.",
        "icon": "fa-broom"
    },
    {
        "name": "Deep Cleaning",
        "description": "Thorough cleaning to remove stubborn dirt and restore freshness.",
        "icon": "fa-spray-can-sparkles"
    },
    {
        "name": "Office & Institutional Cleaning",
        "description": "Reliable cleaning services for offices and institutions.",
        "icon": "fa-building"
    },
    {
        "name": "Hospital Cleaning",
        "description": "Professional cleaning for healthcare facilities.",
        "icon": "fa-hospital"
    },
    {
        "name": "School Cleaning",
        "description": "Keeping learning environments clean and welcoming.",
        "icon": "fa-school"
    },
    {
        "name": "Carpet & Upholstery Cleaning",
        "description": "Specialized cleaning for carpets, sofas and upholstery.",
        "icon": "fa-couch"
    },
    {
        "name": "Bed & Mattress Cleaning",
        "description": "Deep cleaning of beds and mattresses for a fresher sleeping environment.",
        "icon": "fa-bed"
    },
    {
        "name": "Fumigation",
        "description": "Professional fumigation services for homes and businesses.",
        "icon": "fa-bug"
    },
    {
        "name": "Car Deep Cleaning",
        "description": "Detailed cleaning to keep your vehicle looking its best.",
        "icon": "fa-car"
    },
    {
        "name": "Moving Services & House Arrangements",
        "description": "Moving assistance and help arranging your new home.",
        "icon": "fa-truck-moving"
    },
    {
        "name": "Dry Cleaning & Steaming",
        "description": "Professional garment cleaning and steaming services.",
        "icon": "fa-shirt"
    }
]


@app.context_processor
def inject_company():
    return {
        "company": COMPANY
    }


@app.route("/")
def index():
    return render_template(
        "index.html",
        services=SERVICES[:6]
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/services")
def services():
    return render_template(
        "services.html",
        services=SERVICES
    )


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        flash(
            "Thank you for your enquiry! Please contact us on WhatsApp to confirm your booking.",
            "success"
        )
        return redirect(url_for("booking"))

    return render_template(
        "booking.html",
        services=SERVICES
    )


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    )

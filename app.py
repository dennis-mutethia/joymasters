
import os
import re
from datetime import datetime, timezone
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    make_response
)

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
    "website": "https://joymasters.vercel.app",
    "description": (
        "Joymaster's Cleaning Company provides professional "
        "residential and commercial cleaning, upholstery care, "
        "laundry, fumigation and relocation services."
    ),
}


SERVICES = [
    {
        "slug": "general-cleaning",
        "name": "General Cleaning",
        "category": "Residential & Commercial Cleaning",
        "description": "Professional everyday cleaning for homes and business premises.",
        "icon": "fa-broom",
        "keywords": "house home office routine cleaning"
    },
    {
        "slug": "deep-cleaning",
        "name": "Deep Cleaning",
        "category": "Residential & Commercial Cleaning",
        "description": "Thorough cleaning to remove stubborn dirt and restore freshness.",
        "icon": "fa-spray-can-sparkles",
        "keywords": "intensive house apartment office"
    },
    {
        "slug": "office-institutional-cleaning",
        "name": "Office & Institutional Cleaning",
        "category": "Residential & Commercial Cleaning",
        "description": "Reliable cleaning services for offices and institutions.",
        "icon": "fa-building",
        "keywords": "commercial business institution"
    },
    {
        "slug": "hospital-cleaning",
        "name": "Hospital Cleaning",
        "category": "Residential & Commercial Cleaning",
        "description": "Professional cleaning services for healthcare facilities.",
        "icon": "fa-hospital",
        "keywords": "healthcare medical clinic"
    },
    {
        "slug": "school-cleaning",
        "name": "School Cleaning",
        "category": "Residential & Commercial Cleaning",
        "description": "Keeping learning environments clean and welcoming.",
        "icon": "fa-school",
        "keywords": "schools colleges education"
    },
    {
        "slug": "carpet-upholstery-cleaning",
        "name": "Carpet & Upholstery Cleaning",
        "category": "Upholstery, Carpet & Auto Detailing",
        "description": "Specialized cleaning for carpets, sofas and upholstery.",
        "icon": "fa-couch",
        "keywords": "sofa seats furniture carpet"
    },
    {
        "slug": "bed-mattress-cleaning",
        "name": "Bed & Mattress Cleaning",
        "category": "Upholstery, Carpet & Auto Detailing",
        "description": "Deep cleaning of beds and mattresses for a fresher sleeping environment.",
        "icon": "fa-bed",
        "keywords": "mattress bed vacuum steam"
    },
    {
        "slug": "fumigation-pest-control",
        "name": "Fumigation & Pest Control",
        "category": "Fumigation & Pest Control",
        "description": "Professional fumigation services for homes and businesses.",
        "icon": "fa-bug",
        "keywords": "bedbugs cockroaches termites rodents"
    },
    {
        "slug": "car-deep-cleaning",
        "name": "Car Deep Cleaning",
        "category": "Upholstery, Carpet & Auto Detailing",
        "description": "Detailed cleaning to keep your vehicle looking its best.",
        "icon": "fa-car",
        "keywords": "vehicle car interior detailing"
    },
    {
        "slug": "moving-services",
        "name": "Moving Services & House Arrangements",
        "category": "Relocation & Moving Services",
        "description": "Moving assistance and help arranging your new home.",
        "icon": "fa-truck-moving",
        "keywords": "relocation packing transportation office moving"
    },
    {
        "slug": "dry-cleaning-steaming",
        "name": "Dry Cleaning & Steaming",
        "category": "Laundry & Garment Care",
        "description": "Professional garment cleaning and steaming services.",
        "icon": "fa-shirt",
        "keywords": "laundry clothes ironing garments"
    },
]


@app.context_processor
def inject_company():
    return {
        "company": COMPANY,
        "current_year": datetime.now(timezone.utc).year
    }


@app.route("/")
def index():
    return render_template(
        "index.html",
        services=SERVICES[:6],
        page_title=(
            "Professional Cleaning Services in Meru | "
            "Joymaster's Cleaning Company"
        ),
        meta_description=COMPANY["description"]
    )


@app.route("/about")
def about():
    return render_template(
        "about.html",
        page_title="About Us | Joymaster's Cleaning Company",
        meta_description=COMPANY["description"]
    )


@app.route("/services")
def services():
    return render_template(
        "services.html",
        services=SERVICES,
        page_title="Our Cleaning Services | Joymaster's",
        meta_description=(
            "Explore professional cleaning, upholstery, laundry, "
            "fumigation and moving services from Joymaster's."
        )
    )


@app.route("/services/<slug>")
def service_detail(slug):

    service = next(
        (
            item for item in SERVICES
            if item["slug"] == slug
        ),
        None
    )

    if service is None:
        return render_template("404.html"), 404

    return render_template(
        "service_detail.html",
        service=service,
        services=SERVICES,
        page_title=f'{service["name"]} in Meru | Joymaster\'s',
        meta_description=service["description"]
    )


@app.route("/search")
def search():

    query = request.args.get("q", "").strip()

    results = []

    if query:

        terms = re.findall(
            r"[a-z0-9]+",
            query.lower()
        )

        for service in SERVICES:

            searchable = " ".join([
                service["name"],
                service["category"],
                service["description"],
                service["keywords"]
            ]).lower()

            if any(term in searchable for term in terms):
                results.append(service)

    return render_template(
        "search.html",
        query=query,
        results=results,
        page_title="Search Services | Joymaster's",
        meta_description=(
            "Search cleaning and related services offered "
            "by Joymaster's Cleaning Company."
        )
    )


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


@app.route("/booking", methods=["GET", "POST"])
def booking():

    if request.method == "POST":

        flash(
            "Thank you for your enquiry! "
            "Please contact us on WhatsApp to confirm your booking.",
            "success"
        )

        return redirect(url_for("booking"))

    return render_template(
        "booking.html",
        services=SERVICES,
        page_title="Request a Quote | Joymaster's",
        meta_description=(
            "Contact Joymaster's Cleaning Company to enquire "
            "about professional cleaning and related services."
        )
    )


@app.route("/contact")
def contact():
    return render_template(
        "contact.html",
        page_title="Contact Joymaster's Cleaning Company",
        meta_description=(
            "Contact Joymaster's for cleaning, laundry, "
            "fumigation and relocation services in Meru, Kenya."
        )
    )


@app.route("/robots.txt")
def robots():

    response = make_response(
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {COMPANY['website']}/sitemap.xml\n"
    )

    response.headers["Content-Type"] = "text/plain"

    return response


@app.route("/sitemap.xml")
def sitemap():

    pages = [
        url_for("index", _external=True),
        url_for("about", _external=True),
        url_for("services", _external=True),
        url_for("gallery", _external=True),
        url_for("booking", _external=True),
        url_for("contact", _external=True),
    ]

    pages.extend(
        url_for(
            "service_detail",
            slug=service["slug"],
            _external=True
        )
        for service in SERVICES
    )

    xml = render_template(
        "sitemap.xml",
        pages=pages
    )

    response = make_response(xml)
    response.headers["Content-Type"] = "application/xml"

    return response


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get(
            "FLASK_DEBUG",
            "false"
        ).lower() == "true"
    )

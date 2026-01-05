from flask import Blueprint, jsonify, request


marketplace_bp = Blueprint("marketplace", __name__)


PROVIDERS = [
    {
        "id": "1",
        "name": "LegalKart",
        "logo": "⚖️",
        "description": "End-to-end compliance solutions for startups and SMEs.",
        "services": [
            "Company Registration",
            "GST Filing",
            "Tax Compliance",
            "Legal Documentation",
            "Trademark Registration",
        ],
        "rating": 4.8,
        "reviewCount": 1250,
        "pricing": "₹5,000/month onwards",
        "contactEmail": "support@legalkart.com",
        "contactPhone": "+91 98765 43210",
        "website": "www.legalkart.com",
        "specializations": ["Startups", "SMEs", "E-commerce"],
        "yearsInBusiness": 8,
        "clientsServed": 5000,
        "statesServed": [
            "Delhi",
            "Maharashtra",
            "Karnataka",
            "Haryana",
            "Uttar Pradesh",
            "Gujarat",
            "Tamil Nadu",
            "Telangana",
        ],
        "headquarterState": "Delhi",
    },
    {
        "id": "4",
        "name": "ClearTax",
        "logo": "💼",
        "description": "Simplified tax and GST filing platform.",
        "services": ["GST Filing", "Income Tax Filing", "TDS Returns", "Tax Planning", "E-Invoicing"],
        "rating": 4.9,
        "reviewCount": 5000,
        "pricing": "₹4,500/month onwards",
        "contactEmail": "support@cleartax.in",
        "contactPhone": "+91 80 6719 9000",
        "website": "www.cleartax.in",
        "specializations": ["Tax Compliance", "GST", "E-invoicing"],
        "yearsInBusiness": 11,
        "clientsServed": 20000,
        "statesServed": [
            "Karnataka",
            "Maharashtra",
            "Delhi",
            "Gujarat",
            "Tamil Nadu",
            "Haryana",
            "Uttar Pradesh",
            "Rajasthan",
            "West Bengal",
            "Punjab",
        ],
        "headquarterState": "Karnataka",
    },
]


@marketplace_bp.get("/providers")
def providers() -> tuple:
    state = request.args.get("state")
    specialization = request.args.get("specialization")
    top = request.args.get("top")

    results = list(PROVIDERS)
    if state:
        results = [p for p in results if state in p.get("statesServed", [])]
    if specialization:
        specialization_l = specialization.lower()
        results = [
            p
            for p in results
            if any(s.lower().find(specialization_l) >= 0 for s in p.get("specializations", []))
        ]
    if top:
        try:
            limit = int(top)
        except ValueError:
            limit = 3
        results = sorted(results, key=lambda p: p.get("rating", 0), reverse=True)[:limit]

    return jsonify({"providers": results})




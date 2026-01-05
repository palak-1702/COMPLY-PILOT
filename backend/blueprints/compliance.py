from flask import Blueprint, jsonify, request


compliance_bp = Blueprint("compliance", __name__)


# Static data mirrored from frontend structure (simplified)
STANDARD_ITEMS = [
    "Register business name with MCA",
    "File Form INC-32 (SPICe+)",
    "Obtain Digital Signature Certificate (DSC)",
    "Apply for PAN and TAN",
    "Obtain GSTIN registration",
    "Open current bank account",
    "File quarterly tax returns",
    "File GSTR-1 (GST Return)",
    "File GSTR-3B (GST Return)",
    "Pay Electricity Bill",
    "Pay Water Bill",
    "Maintain statutory registers",
]


@compliance_bp.get("")
def list_states() -> tuple:
    # In a real app, drive from DB; here we mirror frontend keys
    states = [
        "Andhra Pradesh",
        "Assam",
        "Bihar",
        "Chhattisgarh",
        "Delhi",
        "Goa",
        "Gujarat",
        "Haryana",
        "Himachal Pradesh",
        "Jharkhand",
        "Karnataka",
        "Kerala",
        "Madhya Pradesh",
        "Maharashtra",
        "Odisha",
        "Punjab",
        "Rajasthan",
        "Tamil Nadu",
        "Telangana",
        "Uttar Pradesh",
        "Uttarakhand",
        "West Bengal",
    ]
    return jsonify({"states": states})


@compliance_bp.get("/checklist")
def get_checklist() -> tuple:
    state = request.args.get("state", "Delhi")
    entity_type = request.args.get("type", "Pvt Ltd")

    items = list(STANDARD_ITEMS)
    if state and state not in {"Delhi", ""}:
        items = items[:]
        items.insert(5, f"Register under {state} Shops & Establishments Act")

    if entity_type == "LLP":
        items[-1] = "Maintain LLP agreement"
    elif entity_type == "Sole Proprietorship":
        items[0] = "Register business name (optional)"
        items[5] = "Open business bank account"

    return jsonify({
        "state": state,
        "type": entity_type,
        "items": items,
    })




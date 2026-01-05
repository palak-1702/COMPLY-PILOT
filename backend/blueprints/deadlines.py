from datetime import datetime, timedelta
from flask import Blueprint, jsonify, request


deadlines_bp = Blueprint("deadlines", __name__)


def add_days(days: int) -> str:
    return (datetime.utcnow() + timedelta(days=days)).isoformat()


def next_month_day(day: int) -> str:
    now = datetime.utcnow()
    month = now.month
    year = now.year
    dt = datetime(year, month, min(day, 28))
    if dt <= now:
        month += 1
        if month > 12:
            month = 1
            year += 1
        dt = datetime(year, month, min(day, 28))
    return dt.isoformat()


@deadlines_bp.get("")
def list_states() -> tuple:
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


@deadlines_bp.get("/upcoming")
def upcoming_deadlines() -> tuple:
    state = request.args.get("state", "Delhi")
    entity_type = request.args.get("type", "Pvt Ltd")
    data = [
        {
            "task": "Register business name with MCA",
            "deadline": add_days(14),
            "description": "Complete name registration within 14 days",
            "recurring": "once",
        },
        {
            "task": "File GSTR-1 (GST Return)",
            "deadline": next_month_day(13),
            "description": "Quarterly GSTR-1 on 13th",
            "recurring": "quarterly",
        },
        {
            "task": "Pay Electricity Bill",
            "deadline": next_month_day(10),
            "description": "Monthly bill payment",
            "recurring": "monthly",
        },
    ]
    if entity_type == "LLP":
        data.append(
            {
                "task": "File annual LLP returns",
                "deadline": add_days(30),
                "description": "Annual returns due in 30 days",
                "recurring": "annually",
            }
        )
    return jsonify({"state": state, "type": entity_type, "deadlines": data})




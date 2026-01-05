from random import randint, uniform
from flask import Blueprint, jsonify, request


ai_bp = Blueprint("ai", __name__)


@ai_bp.post("/predict")
def predict_outcomes() -> tuple:
    payload = request.get_json(silent=True) or {}
    state = payload.get("state", "Delhi")
    product = payload.get("product", "Hemp Bags")
    metric = payload.get("metric", "demand")

    # Placeholder random-based scoring that resembles frontend expectations
    base_score = randint(50, 95)
    confidence = round(uniform(0.55, 0.92), 2)
    growth_next_quarter = randint(3, 15)
    projected_revenue_cr = round(uniform(1.0, 8.0), 2)

    insights = [
        f"{state} shows solid {metric} potential for {product}.",
        "Compliance complexity appears manageable with standard filings.",
        "Focus on top cities and optimize GST filings to improve margins.",
    ]

    return jsonify(
        {
            "state": state,
            "product": product,
            "metric": metric,
            "score": base_score,
            "confidence": confidence,
            "growthNextQuarterPct": growth_next_quarter,
            "projectedRevenueCr": projected_revenue_cr,
            "insights": insights,
        }
    )




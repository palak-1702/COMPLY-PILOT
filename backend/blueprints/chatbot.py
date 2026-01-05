from flask import Blueprint, jsonify, request


chatbot_bp = Blueprint("chatbot", __name__)


FAQS = [
    {
        "question": "What is the difference between Pvt Ltd and LLP?",
        "answer": "A Private Limited Company is a separate legal entity with limited liability. An LLP combines partnership and company features with typically lower compliance costs.",
    },
    {
        "question": "Do I need GSTIN for my business?",
        "answer": "GSTIN is mandatory if turnover exceeds ₹40 lakhs for goods (₹20 lakhs for services) or for interstate supply/e-commerce regardless of turnover.",
    },
]


@chatbot_bp.get("/faqs")
def faqs() -> tuple:
    return jsonify({"faqs": FAQS})


@chatbot_bp.post("/ask")
def ask() -> tuple:
    payload = request.get_json(silent=True) or {}
    query = (payload.get("query") or "").strip().lower()
    if not query:
        return jsonify({"answer": "Please provide a question."}), 400

    # Simple heuristic: return best matching FAQ by substring overlap
    best = None
    for f in FAQS:
        q = f["question"].lower()
        overlap = sum(1 for token in query.split() if token in q)
        if not best or overlap > best[0]:
            best = (overlap, f)

    if best and best[0] > 0:
        return jsonify({"answer": best[1]["answer"], "source": "faq"})

    # Fallback canned response
    return jsonify({
        "answer": "Thanks for your question. Our AI assistant will soon provide detailed guidance. Meanwhile, please provide state and business type for personalized compliance steps.",
        "source": "fallback",
    })




from random import randint, uniform
import os
import json
from flask import Blueprint, jsonify, request
import requests


market_bp = Blueprint("market", __name__)


PRODUCTS = [
    "Hemp Bags",
    "Bamboo Cups",
    "Jute Chairs",
    "Eco Plates",
    "Cotton Totes",
    "Recycled Paper Products",
]

METRICS = [
    {"value": "demand", "label": "Demand Index"},
    {"value": "growth", "label": "Growth %"},
    {"value": "revenue", "label": "Revenue Potential"},
]


def random_state_payload(state_id: str, state_name: str) -> dict:
    demand = randint(45, 98)
    growth = randint(5, 20)
    monthly = [
        {"month": m, "demand": max(40, min(100, demand - 10 + i * 2))}
        for i, m in enumerate(["May", "Jun", "Jul", "Aug", "Sep", "Oct"])
    ]
    revenue_by_product = {p: round(uniform(0.5, 6.8), 1) for p in PRODUCTS[:5]}
    market_size_cr = round(uniform(3.0, 20.0), 1)
    complexity = "High" if demand >= 90 else ("Medium" if demand >= 70 else "Low")
    top_cities = ["Metro-1", "Metro-2", "Metro-3"]
    return {
        "stateId": state_id,
        "stateName": state_name,
        "demandIndex": demand,
        "marketSize": f"₹{market_size_cr} Cr",
        "growthRate": growth,
        "complianceComplexity": complexity,
        "topCities": top_cities,
        "monthlyTrend": monthly,
        "revenueByProduct": revenue_by_product,
    }


@market_bp.get("/products")
def products() -> tuple:
    return jsonify({"products": PRODUCTS})


@market_bp.get("/metrics")
def metrics() -> tuple:
    return jsonify({"metrics": METRICS})


@market_bp.get("/state")
def state_data() -> tuple:
    state_id = request.args.get("id", "DL")
    state_name = request.args.get("name", "Delhi")
    return jsonify(random_state_payload(state_id, state_name))



@market_bp.post("/analyze")
def analyze_product() -> tuple:
    """Analyze a product using OpenAI and return structured market insights.

    Request JSON:
      { "product": str, "category": str | None }

    Response JSON (example minimal):
      {
        "product": "Hemp Bags",
        "category": "Bags",
        "summary": {
          "demandIndex": 88,
          "marketSizeCr": 12.4,
          "growthRatePct": 14,
          "revenuePotentialCr": 6.1,
          "complianceComplexity": "Medium",
          "insights": ["...", "..."]
        }
      }
    """
    payload = request.get_json(silent=True) or {}
    product = (payload.get("product") or "").strip()
    category = (payload.get("category") or "").strip() or None

    if not product:
        return jsonify({"error": "Missing required field: product"}), 400

    api_key = (os.getenv("OPENAI_API_KEY") or "").strip()
    # Remove any spaces or newlines that might be in the key
    api_key = api_key.replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", "")
    
    # Debug: Log first/last chars to verify key is loaded (without exposing the full key)
    print(f"[DEBUG] API Key check: Length={len(api_key)}, Starts with: {api_key[:10] if len(api_key) >= 10 else api_key[:len(api_key)] if api_key else 'EMPTY'}...")
    
    # Validate API key format (OpenAI keys start with sk- and are typically 40+ chars)
    # Only return demo data if key is clearly invalid - otherwise try the API call
    if not api_key:
        print("[DEBUG] ❌ API key is empty - returning demo data")
        return (
            jsonify({
                "error": "OPENAI_API_KEY not found",
                "hint": "Add OPENAI_API_KEY=sk-... to backend/.env file. Get your key from https://platform.openai.com/api-keys",
                "demo_mode": True,
                "product": product,
                "category": category,
                "summary": {
                    "demandIndex": 75,
                    "marketSizeCr": 10.5,
                    "growthRatePct": 12,
                    "revenuePotentialCr": 4.8,
                    "complianceComplexity": "Medium",
                    "insights": [
                        "Using demo data - Add your OpenAI API key for real analysis",
                        "Market shows moderate demand with steady growth potential",
                        "Compliance requirements are standard for this product category"
                    ]
                }
            }),
            200,
        )
    
    # Only block obviously placeholder keys - let valid-looking keys through to the API
    if api_key == "sk-your-api-key-here" or (len(api_key) < 10):
        print(f"[DEBUG] ❌ API key appears to be placeholder or too short - returning demo data")
        return (
            jsonify({
                "error": "OPENAI_API_KEY format invalid",
                "hint": "API key should start with 'sk-' and be at least 40 characters. Check your backend/.env file",
                "demo_mode": True,
                "product": product,
                "category": category,
                "summary": {
                    "demandIndex": 75,
                    "marketSizeCr": 10.5,
                    "growthRatePct": 12,
                    "revenuePotentialCr": 4.8,
                    "complianceComplexity": "Medium",
                    "insights": [
                        "Invalid API key format - Showing demo data",
                        "Ensure your OpenAI API key starts with 'sk-'",
                        "Check backend/.env file for correct key format"
                    ]
                }
            }),
            200,
        )
    
    # Key looks valid - proceed to make API call
    print(f"[DEBUG] ✅ API key format looks valid - proceeding to make OpenAI API call")

    # Build prompt instructing the model to emit strict JSON only
    system_prompt = (
        "You are a market analysis engine for the Indian market. "
        "You must respond with ONLY valid JSON. No additional text, explanations, or markdown. "
        "Provide conservative, realistic estimates based on Indian market conditions."
    )
    
    category_text = f" in the {category} category" if category else ""
    user_prompt = f"""Analyze the market potential for the product "{product}"{category_text} in India.

Provide market analysis data. Return ONLY a valid JSON object with this exact structure:
{{
  "product": "{product}",
  "category": "{category or ""}",
  "summary": {{
    "demandIndex": <integer 0-100>,
    "marketSizeCr": <number in crores>,
    "growthRatePct": <integer percentage>,
    "revenuePotentialCr": <number in crores>,
    "complianceComplexity": "<Low|Medium|High>",
    "insights": ["<insight 1>", "<insight 2>", "<insight 3>"]
  }}
}}

Guidelines:
- demandIndex: 0-100 integer representing market demand strength
- marketSizeCr: Realistic market size estimate in Indian Rupees (Crores)
- growthRatePct: Expected annual growth percentage (integer)
- revenuePotentialCr: Estimated revenue opportunity in Crores
- complianceComplexity: One word: "Low", "Medium", or "High"
- insights: Exactly 3 short insight sentences about the market

Return only the JSON object, nothing else."""

    try:
        print(f"[DEBUG] 🚀 Making OpenAI API request for product: {product}")
        print(f"[DEBUG] Using model: {os.getenv('OPENAI_MODEL', 'gpt-4o-mini')}")
        print(f"[DEBUG] API endpoint: https://api.openai.com/v1/chat/completions")
        # Use Chat Completions JSON mode for strict JSON responses
        resp = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.3,
            },
            timeout=30,
        )
        print(f"[DEBUG] OpenAI API response status: {resp.status_code}")
        resp.raise_for_status()
        data = resp.json()
        content = data["choices"][0]["message"]["content"]
        print(f"[DEBUG] Successfully received response from OpenAI")
    except requests.exceptions.RequestException as e:
        error_msg = str(e)
        status_code = None
        if hasattr(e, 'response') and e.response is not None:
            status_code = e.response.status_code
            try:
                error_detail = e.response.json()
                error_msg = error_detail.get('error', {}).get('message', error_msg)
                error_type = error_detail.get('error', {}).get('type', '')
            except:
                error_msg = f"HTTP {status_code}: {error_msg}"
                error_type = ""
        
        # Provide helpful error messages based on status code
        hint = "Check your OPENAI_API_KEY in backend/.env"
        if status_code == 401:
            hint = "Invalid API key. Make sure OPENAI_API_KEY is correct and active in backend/.env"
        elif status_code == 429:
            hint = "Rate limit exceeded. Wait a moment and try again, or upgrade your OpenAI plan"
        elif status_code == 500 or status_code == 503:
            hint = "OpenAI service temporarily unavailable. Please try again later"
        elif not api_key:
            hint = "API key not found. Add OPENAI_API_KEY=sk-... to backend/.env file"
        
        return jsonify({
            "error": "OpenAI API request failed",
            "details": error_msg,
            "hint": hint,
            "status_code": status_code,
            "demo_mode": True,
            "product": product,
            "category": category,
            "summary": {
                "demandIndex": 75,
                "marketSizeCr": 10.5,
                "growthRatePct": 12,
                "revenuePotentialCr": 4.8,
                "complianceComplexity": "Medium",
                "insights": [
                    f"API Error: {error_msg} - Showing demo data",
                    "Add a valid OpenAI API key for real-time analysis",
                    "Contact support if you need help configuring the API"
                ]
            }
        }), 200  # Return 200 with demo data instead of 502
    except Exception as e:
        return jsonify({
            "error": "Unexpected error",
            "details": str(e)
        }), 500

    # content is a JSON string due to response_format. Parse and forward.
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as e:
        # If JSON parsing fails, create a fallback response
        parsed = {
            "product": product,
            "category": category,
            "summary": {
                "demandIndex": 70,
                "marketSizeCr": 10.0,
                "growthRatePct": 12,
                "revenuePotentialCr": 5.0,
                "complianceComplexity": "Medium",
                "insights": [
                    "Unable to parse AI response, showing default values",
                    "Please check OpenAI API configuration",
                    "Contact support if issue persists"
                ]
            },
            "error": f"Failed to parse AI response: {str(e)}"
        }

    # Ensure product/category echoed and structure is correct
    parsed.setdefault("product", product)
    if category:
        parsed.setdefault("category", category)
    
    # Ensure summary exists with all required fields
    if "summary" not in parsed:
        parsed["summary"] = {}
    
    summary = parsed["summary"]
    summary.setdefault("demandIndex", 70)
    summary.setdefault("marketSizeCr", 10.0)
    summary.setdefault("growthRatePct", 12)
    summary.setdefault("revenuePotentialCr", 5.0)
    summary.setdefault("complianceComplexity", "Medium")
    summary.setdefault("insights", ["Market analysis completed"])

    return jsonify(parsed), 200



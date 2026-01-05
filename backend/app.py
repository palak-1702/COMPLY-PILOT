import os
import sys
from pathlib import Path
from flask import Flask, jsonify
from flask_cors import CORS

# Fix imports for direct execution
if __name__ == "__main__":
    # Add parent directory to path for direct execution
    backend_dir = Path(__file__).parent
    sys.path.insert(0, str(backend_dir.parent))
    from backend.config import load_config
    from backend.blueprints.compliance import compliance_bp
    from backend.blueprints.deadlines import deadlines_bp
    from backend.blueprints.market import market_bp
    from backend.blueprints.marketplace import marketplace_bp
    from backend.blueprints.chatbot import chatbot_bp
    from backend.blueprints.notifications import notifications_bp
    from backend.blueprints.ai import ai_bp
else:
    from .config import load_config
    from .blueprints.compliance import compliance_bp
    from .blueprints.deadlines import deadlines_bp
    from .blueprints.market import market_bp
    from .blueprints.marketplace import marketplace_bp
    from .blueprints.chatbot import chatbot_bp
    from .blueprints.notifications import notifications_bp
    from .blueprints.ai import ai_bp


def create_app() -> Flask:
    app = Flask(__name__)
    load_config(app)

    CORS(
        app,
        resources={r"/api/*": {"origins": os.getenv("CORS_ORIGINS", "*").split(",")}},
        supports_credentials=True,
    )

    # Health
    @app.get("/api/health")
    def health() -> tuple:
        return jsonify({"status": "ok"}), 200

    # Blueprints
    app.register_blueprint(compliance_bp, url_prefix="/api/compliance")
    app.register_blueprint(deadlines_bp, url_prefix="/api/deadlines")
    app.register_blueprint(market_bp, url_prefix="/api/market")
    app.register_blueprint(marketplace_bp, url_prefix="/api/marketplace")
    app.register_blueprint(chatbot_bp, url_prefix="/api/chatbot")
    app.register_blueprint(notifications_bp, url_prefix="/api/notify")
    app.register_blueprint(ai_bp, url_prefix="/api/ai")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")




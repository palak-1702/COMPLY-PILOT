
  # ComplyPilot MVP Development

  This is a code bundle for ComplyPilot MVP Development. The original project is available at https://www.figma.com/design/qxAk4a3CqsicJPDCGaXWi8/ComplyPilot-MVP-Development.

  ## Running the code

  Run `npm i` to install the dependencies.

  Run `npm run dev` to start the development server.
  
  ## Backend (Flask)
  
  A Python Flask backend is provided under `backend/`.
  
  - Create a virtual environment and install deps:
    - `cd backend`
    - `python -m venv .venv`
    - `./.venv/Scripts/activate` (Windows) or `source .venv/bin/activate` (macOS/Linux)
    - `pip install -r requirements.txt`
  - Copy `env.example` to `.env` and set credentials if you want real email/WhatsApp sending.
  - Start the API server:
    - `python -m backend.app`
  - Health check: `GET http://localhost:5000/api/health`
  
  ### API overview
  - `/api/compliance`:
    - `GET /api/compliance` → list states
    - `GET /api/compliance/checklist?state=Delhi&type=Pvt Ltd` → compliance checklist
  - `/api/deadlines`:
    - `GET /api/deadlines` → list states
    - `GET /api/deadlines/upcoming?state=Delhi&type=Pvt Ltd` → upcoming deadlines
  - `/api/market`:
    - `GET /api/market/products` → products list
    - `GET /api/market/metrics` → metrics list
    - `GET /api/market/state?id=DL&name=Delhi` → market data for a state
  - `/api/marketplace`:
    - `GET /api/marketplace/providers?state=Delhi&specialization=GST&top=3`
  - `/api/chatbot`:
    - `GET /api/chatbot/faqs` → FAQs
    - `POST /api/chatbot/ask` `{ "query": "..." }`
  - `/api/notify`:
    - `POST /api/notify/email` `{ to, subject, body }`
    - `POST /api/notify/whatsapp` `{ to, message }`
      - If credentials not set, requests run in dry-run mode
  - `/api/ai`:
    - `POST /api/ai/predict` `{ state, product, metric }` → random placeholder prediction
  
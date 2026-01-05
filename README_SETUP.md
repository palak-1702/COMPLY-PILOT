# ComplyPilot MVP - Setup Instructions

## Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create `.env` file in backend directory:**
   ```env
   FLASK_DEBUG=true
   PORT=5000
   SECRET_KEY=dev-secret-key-change-in-production
   CORS_ORIGINS=http://localhost:3000,http://localhost:3001,http://localhost:5173,http://127.0.0.1:5173
   
   # OpenAI API Configuration
   OPENAI_API_KEY=sk-your-openai-api-key-here
   OPENAI_MODEL=gpt-4o-mini
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the backend server:**
   ```bash
   python app.py
   ```
   
   The backend will start on `http://localhost:5000`

## Frontend Setup

1. **Install Node.js dependencies (if not already done):**
   ```bash
   npm install
   ```

2. **Start the development server:**
   ```bash
   npm run dev
   ```
   
   The frontend will start on `http://localhost:3000` (or next available port)

## Testing the Connection

1. **Check backend health:**
   Open browser to `http://localhost:5000/api/health`
   Should return: `{"status": "ok"}`

2. **Test Market Insights:**
   - Go to Market Insights tab
   - Enter a product name (e.g., "Hemp Bags")
   - Optionally enter a category
   - Click "Search"
   - The app will call OpenAI API and display market insights

## Troubleshooting

### Backend not starting:
- Check if port 5000 is available
- Verify Python version (3.8+)
- Check that all dependencies are installed: `pip list`

### Frontend can't connect to backend:
- Verify backend is running on port 5000
- Check browser console for CORS errors
- Verify vite.config.ts proxy configuration

### OpenAI API errors:
- Make sure OPENAI_API_KEY is set in backend/.env
- Verify the API key is valid and has credits
- Check backend logs for detailed error messages

### 502 Bad Gateway:
- Backend might not be running
- Check backend terminal for errors
- Verify the `/api/market/analyze` endpoint is accessible



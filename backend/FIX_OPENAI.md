# Fix OpenAI API Key Issue

## Problem
The OpenAI API is failing because the API key in `.env` file has formatting issues.

## Solution

1. **Check your .env file** in the `backend/` directory:
   ```env
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```
   
2. **Important formatting rules:**
   - NO space after the `=` sign
   - NO quotes around the key
   - NO line breaks in the middle of the key
   - The key should be on a single line
   
3. **Correct format:**
   ```env
   OPENAI_API_KEY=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
   ```

4. **Get your API key:**
   - Go to https://platform.openai.com/api-keys
   - Sign in or create an account
   - Click "Create new secret key"
   - Copy the key immediately (you can't see it again)
   - Paste it in backend/.env file without spaces

5. **Restart the backend server** after updating .env:
   ```bash
   cd backend
   python app.py
   ```

## Current Status
The system will automatically return demo data if the API key is missing or invalid, so the app will still work but with sample data instead of real AI analysis.

## Testing
1. Make sure backend/.env has: `OPENAI_API_KEY=sk-proj-...` (no spaces)
2. Restart backend server
3. Try searching for a product in Market Insights tab
4. Check backend terminal for any error messages


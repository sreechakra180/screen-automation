import os
print("API Key Status:", "✅ Set" if os.environ.get("GROQ_API_KEY") else "❌ Not Set")
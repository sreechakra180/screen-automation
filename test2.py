import os
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

# Get API key from env
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise Exception("❌ GROQ_API_KEY is not set in the environment or .env file")

# Create Groq client
client = Groq(api_key=api_key)

# Test a prompt
response = client.chat.completions.create(
    model="llama3-8b-8192",
    messages=[{"role": "user", "content": "Say Hello"}],
    temperature=0.2
)

print(response.choices[0].message.content)

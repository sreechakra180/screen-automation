import os
import json
import sys
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_api_key():
    """Get API key with validation"""
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise EnvironmentError("❌ GROQ_API_KEY environment variable not set")
    if not api_key.startswith("gsk_"):
        raise ValueError("❌ Invalid API key format. Keys must start with 'gsk_'")
    return api_key

def execute_command(voice_input: str, screen_text: str) -> dict:
    """
    Enhanced desktop automation assistant using Groq LLM
    """
    try:
        client = Groq(api_key=get_api_key())

        prompt = f"""
You are my intelligent desktop automation assistant. Analyze the user's voice command and current screen content to determine the appropriate automation action.

🎤 VOICE COMMAND: "{voice_input}"
🖥️ SCREEN CONTENT (OCR): "{screen_text}"

Your task is to respond ONLY with a JSON object containing ONE of these actions:
- "type": For typing text into fields
- "click": For clicking buttons, links, or coordinates
- "scroll": For scrolling up/down by pixel amount
- "open_app": For launching applications
- "extract_and_type": For reading from screen then typing

EXAMPLE RESPONSES:
- Typing text: {{"action": "type", "target": "search_field", "value": "ChatGPT examples"}}
- Clicking button: {{"action": "click", "target": "submit_button", "value": ""}}
- Scrolling: {{"action": "scroll", "target": "down", "value": "500"}}
- Opening app: {{"action": "open_app", "target": "chrome.exe", "value": ""}}
- Extract and type: {{"action": "extract_and_type", "target": "form_field", "value": ""}}

CONSTRAINTS:
- Respond ONLY with valid JSON
- No explanations, comments, or additional text
- Use specific element names from screen content when possible
- Infer missing details logically
- Prioritize user safety and system stability

JSON FORMAT:
{{
  "action": "required_action_type",
  "target": "optional_target_element",
  "value": "action_parameter_or_text"
}}
"""

        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.1,
            max_tokens=300
        )

        result = json.loads(response.choices[0].message.content)

        required_fields = {"action", "value"}
        if not all(field in result for field in required_fields):
            raise ValueError("Invalid response format from AI")

        return result

    except json.JSONDecodeError:
        return {"action": "error", "value": "AI response not valid JSON"}
    except Exception as e:
        return {"action": "error", "value": f"Automation error: {str(e)}"}

def main():
    """Example usage with sample data"""
    try:
        voice_command = "Open Chrome and search for ChatGPT"
        screen_content = "Desktop icons: Chrome, Firefox, Edge | Taskbar visible"

        print("🔧 Desktop Automation Assistant")
        print(f"🎤 Command: {voice_command}")
        print(f"🖥️ Screen: {screen_content}")
        print("\n🤖 Processing...\n")

        result = execute_command(voice_command, screen_content)

        print("📋 Automation Instructions:")
        print(json.dumps(result, indent=2))

        # Optional: Execute based on response
        # if result["action"] == "open_app":
        #     os.system(f"start {result['target']}")

    except Exception as e:
        print(f"❌ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()

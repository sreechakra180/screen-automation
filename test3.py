import os
import json
import subprocess
import pyautogui
import time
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
    """Get automation instructions from Groq AI"""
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

def perform_automation(instruction: dict):
    """Execute the automation action based on AI instructions"""
    try:
        action = instruction.get("action", "")
        target = instruction.get("target", "")
        value = instruction.get("value", "")
        
        print(f"\n🤖 Performing: {action} {target} with value: '{value}'")
        
        if action == "open_app":
            open_application(target)
        elif action == "type":
            type_text(value)
        elif action == "click":
            click_element(target)
        elif action == "scroll":
            scroll_page(target, value)
        elif action == "extract_and_type":
            extract_and_type(target, value)
        else:
            print(f"⚠️ Unknown action: {action}")
            
        print("✅ Action completed successfully!")
        
    except Exception as e:
        print(f"❌ Automation failed: {str(e)}")

def open_application(app_name: str):
    """Open an application"""
    try:
        print(f"📱 Opening {app_name}...")
        if app_name.lower() == "chrome.exe":
            subprocess.Popen(["start", "chrome"], shell=True)
        elif app_name.lower() == "notepad.exe":
            subprocess.Popen(["notepad"], shell=True)
        elif app_name.lower() == "calculator":
            subprocess.Popen(["calc"], shell=True)
        else:
            print(f"⚠️ Application {app_name} not implemented yet")
    except Exception as e:
        raise Exception(f"Failed to open {app_name}: {str(e)}")

def type_text(text: str):
    """Type text into the active window"""
    try:
        print(f"⌨️ Typing: {text}")
        pyautogui.write(text, interval=0.05)
    except Exception as e:
        raise Exception(f"Failed to type text: {str(e)}")

def click_element(element: str):
    """Click on an element (simplified - would need image recognition in real app)"""
    try:
        print(f"🖱️ Clicking on: {element}")
        # In a real app, you'd use image recognition or coordinates
        # For now, just move to center of screen and click
        pyautogui.click(pyautogui.size()[0]//2, pyautogui.size()[1]//2)
    except Exception as e:
        raise Exception(f"Failed to click {element}: {str(e)}")

def scroll_page(direction: str, amount: str):
    """Scroll the page"""
    try:
        print(f"📜 Scrolling {direction} by {amount} pixels")
        amount = int(amount)
        if direction.lower() == "down":
            pyautogui.scroll(-amount)
        else:
            pyautogui.scroll(amount)
    except Exception as e:
        raise Exception(f"Failed to scroll: {str(e)}")

def extract_and_type(element: str, text: str):
    """Extract text from screen and type (placeholder for OCR)"""
    try:
        print(f"🔍 Extracting from {element} and typing: {text}")
        # In a real app, you'd use OCR to read from screen
        # For now, just type the provided text
        type_text(text)
    except Exception as e:
        raise Exception(f"Failed extract and type: {str(e)}")

def main():
    """Main function with enhanced user interaction"""
    try:
        print("🔧 Desktop Automation Assistant")
        print("=" * 50)
        
        # Get user input
        voice_command = input("🎤 Enter your voice command: ").strip()
        screen_content = input("🖥️ Enter screen content (OCR): ").strip()
        
        print("\n🤖 Processing your request...\n")
        
        # Get AI instructions
        result = execute_command(voice_command, screen_content)
        
        print("📋 AI Instructions:")
        print(json.dumps(result, indent=2))
        
        # Execute the automation
        if result["action"] != "error":
            perform_automation(result)
        else:
            print("❌ AI returned an error")
            
    except KeyboardInterrupt:
        print("\n🛑 Automation cancelled by user")
    except Exception as e:
        print(f"❌ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
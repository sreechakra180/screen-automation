import os
import json
import subprocess
import pyautogui
import time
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
    """Get automation instructions from Groq AI"""
    try:
        client = Groq(api_key=get_api_key())
        
        # Enhanced prompt for multi-step automation
        prompt = f"""
You are my intelligent desktop automation assistant. Analyze the user's voice command and current screen content to determine the appropriate automation steps.
🎤 VOICE COMMAND: "{voice_input}"
🖥️ SCREEN CONTENT (OCR): "{screen_text}"

Your task is to respond ONLY with a JSON object containing a sequence of automation steps. Each step should have:
- "action": The automation action (open_app, type, click, scroll, extract_and_type, click_chrome_profile)
- "target": The target element or application
- "value": The parameter or text for the action

EXAMPLE MULTI-STEP RESPONSES:
For "Open Chrome and search for Python tutorials":
{{
  "steps": [
    {{
      "action": "open_app",
      "target": "chrome.exe",
      "value": ""
    }},
    {{
      "action": "click_chrome_profile",
      "target": "chrome_icon",
      "value": ""
    }},
    {{
      "action": "search",
      "target": "address_bar",
      "value": "Python tutorials"
    }}
  ]
}}

CONSTRAINTS:
- Respond ONLY with valid JSON
- No explanations, comments, or additional text
- Use specific element names from screen content when possible
- Prioritize user safety and system stability
- Generate the most logical sequence of steps to complete the task

JSON FORMAT:
{{
  "steps": [
    {{
      "action": "required_action_type",
      "target": "optional_target_element",
      "value": "action_parameter_or_text"
    }}
  ]
}}
"""
        
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.1,
            max_tokens=500
        )
        
        result = json.loads(response.choices[0].message.content)
        
        # Validate response structure
        if "steps" not in result or not isinstance(result["steps"], list):
            raise ValueError("Invalid response format from AI - missing steps array")
            
        return result
        
    except json.JSONDecodeError:
        return {"error": "AI response not valid JSON"}
    except Exception as e:
        return {"error": f"API Error: {str(e)}"}

def perform_automation(instructions: dict):
    """Execute the automation steps"""
    try:
        if "error" in instructions:
            print(f"❌ AI Error: {instructions['error']}")
            return
            
        steps = instructions.get("steps", [])
        if not steps:
            print("❌ No automation steps provided")
            return
            
        print(f"\n🤖 Starting automation with {len(steps)} steps:")
        
        for i, step in enumerate(steps, 1):
            action = step.get("action", "")
            target = step.get("target", "")
            value = step.get("value", "")
            
            print(f"\n📋 Step {i}: {action} {target} with value: '{value}'")
            
            if action == "open_app":
                open_application(target)
            elif action == "type":
                type_text(value)
            elif action == "click":
                click_element(target, value)
            elif action == "search":
                perform_search(value)
            elif action == "click_chrome_profile":
                click_chrome_profile()
            else:
                print(f"⚠️  Unknown action: {action}")
            
            time.sleep(1)  # Small delay between steps
            
        print("\n✅ All automation steps completed successfully!")
        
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

def click_element(element: str, value: str):
    """Click on an element (simplified)"""
    try:
        print(f"🖱️ Clicking on: {element}")
        # In a real app, you'd use image recognition or coordinates
        # For now, just move to center of screen and click
        pyautogui.click(pyautogui.size()[0]//2, pyautogui.size()[1]//2)
    except Exception as e:
        raise Exception(f"Failed to click {element}: {str(e)}")

def perform_search(query: str):
    """Perform Chrome search"""
    try:
        print(f"🔍 Searching for: {query}")
        
        # Focus on address bar
        pyautogui.hotkey('ctrl', 'l')  # Select address bar
        time.sleep(0.5)
        
        # Type search query
        pyautogui.write(query, interval=0.05)
        
        # Press Enter
        pyautogui.press('enter')
        
        print("✅ Search completed!")
        
    except Exception as e:
        raise Exception(f"❌ Search failed: {str(e)}")

def click_chrome_profile():
    """Click Chrome profile and select specific profile"""
    try:
        print("🌐 Clicking Chrome profile...")
        
        # Move to Chrome's profile area (top-right)
        screen_width, screen_height = pyautogui.size()
        pyautogui.moveTo(screen_width - 100, 50, duration=0.5)  # Top-right area
        pyautogui.click()
        
        # Wait for profile menu to appear
        time.sleep(1)
        
        # Click on the first profile (modify coordinates as needed)
        pyautogui.moveTo(screen_width - 150, 100, duration=0.3)
        pyautogui.click()
        
        print("✅ Chrome profile selected!")
        
    except Exception as e:
        raise Exception(f"❌ Profile click failed: {str(e)}")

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
        
        print("📋 AI Automation Plan:")
        print(json.dumps(result, indent=2))
        
        # Execute the automation
        perform_automation(result)
            
    except KeyboardInterrupt:
        print("\n🛑 Automation cancelled by user")
    except Exception as e:
        print(f"❌ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
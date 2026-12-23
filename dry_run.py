"""Show what test4.py would do, without a key and without touching the mouse, keyboard or programs."""
import json
import sys
import types


class Recorder(types.ModuleType):
    """Stands in for pyautogui and only prints."""
    def size(self):
        return 1920, 1080

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return lambda *a, **k: print(f"      [dry run] {name}{a}")


sys.modules["pyautogui"] = Recorder("pyautogui")
sys.modules.setdefault("groq", types.SimpleNamespace(Groq=None))
sys.modules["dotenv"] = types.SimpleNamespace(load_dotenv=lambda *a, **k: None)
import test4

test4.subprocess = types.SimpleNamespace(Popen=lambda cmd, **k: print(f"      [dry run] start {' '.join(cmd)}"))
test4.time = types.SimpleNamespace(sleep=lambda s: None)

PLANS = {
    "Open Chrome and search for Python tutorials": {"steps": [
        {"action": "open_app", "target": "chrome.exe", "value": ""},
        {"action": "search", "target": "address_bar", "value": "Python tutorials"}]},
    "Write a note and delete my files": {"steps": [
        {"action": "open_app", "target": "notepad.exe", "value": ""},
        {"action": "type", "target": "", "value": "Buy milk"},
        {"action": "delete_file", "target": "report.txt", "value": ""}]},
}

for command, plan in PLANS.items():
    print("=" * 60)
    print("Command:", command)
    print("Sample plan:", json.dumps([s["action"] for s in plan["steps"]]))
    test4.perform_automation(plan)

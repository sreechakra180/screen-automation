# VisionOS-Agent - Desktop Automation Runtime Environment

A production-scale desktop automation runtime environment executing vision-language model commands through OCR-guided GUI automation and native OS integrations.

# Overview
Traditional robotic process automation (RPA) systems rely on fragile, coordinate-based scripts that break whenever screen resolutions or UI layouts shift. `VisionOS-Agent` establishes a robust, vision-guided computer control framework. It captures live desktop screen states, runs high-fidelity optical character recognition (OCR) via Tesseract, parses screen elements, and dispatches real-time screenshot structures to LLMs (via Groq API). By executing structured JSON action scripts (mouse movements, clicks, keystrokes, clipboard actions) on the native OS, it enables resilient, cognitive desktop automation.

# Core Engineering Highlights
* **OCR-Guided Interactive Anchor Detection**: Employs Tesseract OCR and PIL image processing to locate textual buttons and UI inputs on screen, avoiding coordinate dependency.
* **Non-Blocking Execution Loop**: Orchestrates asynchronous tasks and UI capture loops without freezing, utilizing Python multi-threading.
* **Dynamic Action Dispatcher**: Parses structured JSON response payloads into safe, localized system calls (`pyautogui`).
* **Emergency Fail-Safe Protocols**: Configures mouse-corner failsafes (`FAILSAFE = True`) and precise execution delays to prevent runaway interface loops.

# What Makes This Project Different
`VisionOS-Agent` does not just blindly type keystrokes. It coordinates visual feedback (screenshots + OCR) with LLM prompt history to verify actions. The agent reads clipboard text, tracks active window handles (`winreg` & `win32gui`), and uses image analysis to confirm the success of each action before executing the next instruction in its queue, matching enterprise-level robustness.

# System Architecture
```mermaid
graph TD
    Client[Python Automation Agent] --> |Capture Screen| PIL[PIL Image Capture]
    PIL --> |Process Frame| OCR[Tesseract OCR Engine]
    OCR --> |Extract Coordinates| TextMap[Screen Text Coordinates]
    Client --> |Send Context + Image Map| Groq[Groq API Gateway]
    Groq --> |Return Command JSON| Parser[Action Specification Parser]
    Parser --> |Execute Calls| PyAutoGUI[PyAutoGUI OS Controller]
```
* **Vision Ingestion Layer**: Captures and processes desktop screenshots in memory.
* **Cognitive Decision Engine**: Routes system states and text coordinates to Groq APIs.
* **Hardware Interfacer**: Translates model instructions into native mouse and keyboard events.

# Tech Stack & Engineering Rationale
* **Python** -> Rapid system script compilation and rich automation library ecosystem.
* **PyAutoGUI** -> Native, cross-platform mouse and keyboard event emulation.
* **Pytesseract (OCR)** -> Local text extraction from image matrices without cloud overhead.
* **Groq API** -> High-speed LLM inference enabling low-latency decision cycles.
* **pyperclip** -> System clipboard integrations for transferring texts between applications.

# Engineering Challenges Solved
* **Dynamic Resolution and Layout Shifts**: Coordinate-based clicking fails when windows are resized or layouts change. The agent resolves this by running local OCR: it scans the screen for the target text label (e.g. "Submit"), calculates the bounding box midpoint, and moves the mouse directly to that spatial location, maintaining layout-agnostic execution.

# Future Expansion
* **Local Vision Models**: Integrate local vision LLMs (e.g. Florence-2 or Qwen-VL) to remove external API dependency.
* **Self-Healing Automation Flows**: Implement automatic error correction (e.g. retrying or closing error popups when detected).
* **Multi-App Orchestration**: Build complex recipes that coordinate actions across web browsers, terminals, and design tools.

# Developer Notes
This runtime environment is the result of iterative development in desktop systems integration. Early architectures were single-threaded and coordinate-dependent; the current system uses multi-threaded OCR feedback loops to deliver resilient desktop control.

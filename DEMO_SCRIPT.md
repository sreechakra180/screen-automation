# Demo script: Screen Assistant

Video: [watch the video](https://sreechakra180.github.io/project-videos/screen-automation/) (2:46, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Tell the computer what to do | Open the browser, click, type, press enter. We do that a hundred times a day. |
| 0:06 | Tell the computer what to do | With this assistant, you write one sentence. A language model makes the plan, and the program does it. |
| 0:13 | What it can do | These are the main features. Plan as a list of steps. Opens programs, types, searches. |
| 0:20 | What it can do | Also: skips actions it does not know. Dry run without any risk. |
| 0:25 | Architecture | The request goes to a language model. |
| 0:28 | Architecture | The plan comes back as a list. The program checks each action, and then moves the mouse and types. |
| 0:35 | One run, step by step | Here is one run, step by step. Read the request. Ask the model for a plan. |
| 0:41 | One run, step by step | Then: check each action. Run the step. |
| 0:45 | A dry run | I did not want it to control this computer. So this run only prints what it would do. |
| 0:50 | A dry run | The plan has two steps: open Chrome, and search. |
| 0:55 | A dangerous step | The second plan also wants to delete a file. This action is unknown, so nothing happens. |
| 1:01 | A dangerous step | But then it says: all steps completed successfully. That is simply not true. |
| 1:07 | A short list of actions | This is the most important protection. The model can choose only from five actions. |
| 1:13 | A short list of actions | Everything else ends here. |
| 1:15 | Which programs? | It can open only three programs: Chrome, the editor, and the calculator. That is a good limit. |
| 1:23 | Where does it click? | It cannot find a button. It always clicks in the middle of the screen, and hopes. |
| 1:28 | How the plan is requested | The request asks for a fixed format: a list of steps, each with an action, a target, and a value. |
| 1:35 | How the plan is requested | The temperature is low, so the same sentence should give nearly the same plan. |
| 1:40 | How the plan is requested | If the answer has no list of steps, it is refused, and nothing moves. |
| 1:46 | One line to repair | The success message should count the skipped steps. For example: two of three steps done, one was unknown. |
| 1:53 | Design choices | Why is it built this way? A fixed list of actions limits what the model can do. |
| 1:59 | Size and tools | It is built with Python, Groq and PyAutoGUI. |
| 2:03 | Size and tools | In total, it has about 500 lines of code in 9 files. There are no automated tests yet. |
| 2:10 | What a reviewer should know | The model's text is typed without asking. Show the plan first, and wait for a yes. |
| 2:16 | What a reviewer should know | If a terminal is open, typed text can become a command. So check the active window. |
| 2:22 | What a reviewer should know | The model was not called here, because there is no key. The plans are samples. |
| 2:28 | What a reviewer should know | And there are no automated tests yet. |
| 2:31 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:36 | Run it yourself | Its status today: demo mode, dry run without key. |
| 2:40 | Closing card | Next: find the button in the picture, and ask before each risky step. |

<!-- detailed-video:end -->

# Demo script: Screen Assistant

Video: [watch the video](https://sreechakra180.github.io/project-videos/screen-automation/) (2:54, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | All steps completed successfully. Except one. | In my dry run, the assistant refused to delete a file, which was right. Then it reported that every step was done. |
| 0:07 | Tell the computer what to do | Open the browser, click, type, press enter. We do that a hundred times a day. |
| 0:13 | Tell the computer what to do | With this assistant, you write one sentence. A language model makes the plan, and the program does it. |
| 0:21 | What it can do | These are the main features. Plan as a list of steps. Opens programs, types, searches. |
| 0:28 | What it can do | Also: skips actions it does not know. Dry run without any risk. |
| 0:33 | Architecture | The request goes to a language model. |
| 0:36 | Architecture | The plan comes back as a list. The program checks each action, and then moves the mouse and types. |
| 0:43 | One run, step by step | Here is one run, step by step. Read the request. Ask the model for a plan. |
| 0:49 | One run, step by step | Then: check each action. Run the step. |
| 0:53 | A dry run | I did not want it to control this computer. So this run only prints what it would do. |
| 0:58 | A dry run | The plan has two steps: open Chrome, and search. |
| 1:03 | A dangerous step | The second plan also wants to delete a file. This action is unknown, so nothing happens. |
| 1:09 | A dangerous step | But then it says: all steps completed successfully. That is simply not true. |
| 1:15 | A short list of actions | This is the most important protection. The model can choose only from five actions. |
| 1:21 | A short list of actions | Everything else ends here. |
| 1:23 | Which programs? | It can open only three programs: Chrome, the editor, and the calculator. That is a good limit. |
| 1:30 | Where does it click? | It cannot find a button. It always clicks in the middle of the screen, and hopes. |
| 1:36 | How the plan is requested | The request asks for a fixed format: a list of steps, each with an action, a target, and a value. |
| 1:43 | How the plan is requested | The temperature is low, so the same sentence should give nearly the same plan. |
| 1:48 | How the plan is requested | If the answer has no list of steps, it is refused, and nothing moves. |
| 1:53 | One line to repair | The success message should count the skipped steps. For example: two of three steps done, one was unknown. |
| 2:01 | Design choices | Why is it built this way? A fixed list of actions limits what the model can do. |
| 2:07 | Size and tools | It is built with Python, Groq and PyAutoGUI. |
| 2:11 | Size and tools | In total, it has about 500 lines of code in 9 files. There are no automated tests yet. |
| 2:18 | What a reviewer should know | The model's text is typed without asking. Show the plan first, and wait for a yes. |
| 2:24 | What a reviewer should know | If a terminal is open, typed text can become a command. So check the active window. |
| 2:30 | What a reviewer should know | The model was not called here, because there is no key. The plans are samples. |
| 2:36 | What a reviewer should know | And there are no automated tests yet. |
| 2:38 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:43 | Run it yourself | Its status today: demo mode, dry run without key. |
| 2:48 | Closing card | Next: find the button in the picture, and ask before each risky step. |

<!-- detailed-video:end -->

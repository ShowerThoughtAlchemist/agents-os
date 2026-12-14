# agents-os: quick start

**What it is.** agents-os is a small team of Claude agents that works for you, inside the Claude desktop app. One agent is your chief of staff (CoS). You give it your work; it plans each task, hands it to the right specialist, checks the result, and brings you only what needs you. Each specialist (a "lane") owns one part of your job, keeps its own notes, and gets better each time you correct it.

**How it runs: loops inside loops.** Everything in agents-os is an agentic loop: do the work, check it, fix it, repeat until the check passes. You and your CoS run the outer loop. Your CoS and the lanes run the next one, briefs out and reports back. Each lane runs its own loop on every task, and inside a lane, a worker and a reviewer go back and forth until nothing is left to fix. A learning loop around all of it turns what each task taught into better rules. The README shows the full picture.

**What you will have at the end of setup:**
- A CoS you have named, that knows your job, your tools and how you like to be written to.
- Your first lane, open and tested end to end on one real task of yours.
- A board page that shows what every agent is doing and what is waiting for you.
- Rules on what agents may do alone, what they must ask you first, and what they may never do.
- Your agents-os folder backed up to your Google Drive.

**How long it takes.** About two hours for the start steps and the CoS's questions; you can split it. Then the CoS builds the foundations and your first lane over the next day or two. You answer its questions and do the few steps only you can do, such as opening a session or approving an install.

**What you need.** A work Claude account with the desktop app, your work Google account, Google Drive for desktop, and permission to install two free tools (or IT's help). The start steps list the details.

**Start here.** The easiest way: open a chat at claude.ai, paste https://github.com/ShowerThoughtAlchemist/agents-os and say "Read this and help me set it up." Claude walks you through each step until your CoS takes over. Or follow the start steps yourself:
- Windows: `start-steps-windows.md`
- Mac: `start-steps-mac.md` (new: not yet walked through on a live Mac)

## Once it's running

Talk to your CoS. It plans the work, hands it to lanes, and brings you only what needs you. A few things you can ask for by name, in any session:

- **"Clear point."** When a session's chat gets long (the app warns that its context is nearly full), ask that session for a clear point, or ask your CoS to get one from a lane. It saves everything to its files first, then gives you a short prompt. Type `/clear` in that session and paste the prompt: it carries on with the same task, with a fresh chat. Use this instead of letting the app squash the chat.
- **Learning on its own.** At the end of every task, each agent notes what the task seemed to teach. Nothing becomes a rule until your CoS has checked it. Once a week your CoS shows you what it approved, and you can overturn any of it. It asks you about the ones that need your call.
- **"Grow."** After a task where you corrected things or chose between options, ask the session to grow. It writes what it learned into its own files, so the next task starts better. It is the deeper version of the step above, and it never runs on its own.
- **The weekly review.** Once a week your CoS runs the improver, a helper that reads every rule and note in the system and finds clashes, repeats and stale entries. Your CoS brings you the changes it proposes, each explained. Nothing changes until you say yes. You can also ask for one any time.
- **"Stop all" and "resume."** Stop every lane safely: each one finishes the step it is on first. Say "resume" to start them again.
- **Handover.** Only for moving work to a new session or another lane on purpose (a new model, for example). Your CoS starts it; you rarely need it.
- **Alerts.** If a lane finds something urgent during a task (a post that could hurt the company, say), it tells your CoS at once. Lanes don't go looking for these on their own.
- **Questions about the system.** Ask any session "how do I…" or "what is…" about agents-os. It answers from the system's own guides. If they don't cover it, it says so and your CoS adds the answer to this guide.
- **"Help improve agents-os."** agents-os is free and still young: parts of it are marked as not yet proven. After a week or two of use, ask your CoS to "help improve agents-os for others". It writes a short report on which of those parts worked on your computer. It tests nothing: it goes by its own records and by how the system runs day to day. The report holds no personal data: no names, no company, nothing about your work. You read it first. If you want to share it, post it as a new issue at github.com/ShowerThoughtAlchemist/agents-os/issues (you need a free GitHub account), or send it to the maker on X, @showeralchemist (x.com/showeralchemist), or to whoever shared agents-os with you. Nothing is sent for you.
- **Questions.** Your CoS asks you questions labelled Q1, Q2, each with what it's about, the options and its pick. Answer by number. In a summary, QS1 means a question you have already answered.

**After an app restart,** your lanes don't come back on their own. Open each one again from the sidebar, and say yes if the app asks whether you trust the folder. **After a usage limit,** wait for the reset time, then type `resume` to your CoS.

# agents-os start steps: Windows

Do these in order, on your Windows work laptop. Each step is one action, then what you should see, then what to do if you don't.

- Words in **bold** are buttons or menu items to click.
- Text in brackets, like (your CoS's name), is a blank: type your own words in its place, without the brackets.
- You'll type only a few short words yourself, like `resume`. Anything longer, your chief of staff (CoS) will give you word for word.
- Where a step says "ask IT" or "ask the Claude Owner", that means your IT contact, or whoever manages your company's Claude team. If you don't know who that is, ask your manager.

The button names below were checked against Claude's, Google's and Microsoft's help pages on 2 Dec 2026. They have not yet been walked through on a work laptop, so a label may differ slightly. If it does, pick the closest match and tell your CoS later.

## Step 0: what you need before you start

- **A work Claude account** (your company's, not a personal one), with the Claude desktop app installed and signed in. If you don't have the app: go to claude.com/download, download the Windows version, run it, then open **Claude** from the Start menu and sign in with your work email. You should see a **Code** tab at the top of the window. No **Code** tab: update the app (in the app's menu, **Check for updates**), and if it's still missing, ask the Claude Owner.
- **Your work Google account.**
- **Google Drive for desktop**, installed and signed in to your work Google account. You should see its icon (a coloured triangle) in the system tray, bottom right of the screen; click the **^** arrow there if the icons are hidden. If you don't have it: download it from google.com/drive/download, run `GoogleDriveSetup.exe`, click **Yes** if Windows asks, click **Get started**, then **Sign in**, and sign in in the browser page that opens.
- **Permission to install two free tools (Git and Python)**, or IT on hand to install them. Your CoS asks before it installs anything. If your laptop asks for an administrator password you don't have, IT will need to do it.
- **About two hours.** You can stop between steps and come back.

Tip: the easiest way through these steps is with Claude beside you. Open a normal chat at claude.ai (or in the Claude app, outside the **Code** tab), paste this project's link, https://github.com/ShowerThoughtAlchemist/agents-os, and say: "Read this and help me set it up on Windows." It walks you through each step and answers your questions until your chief of staff takes over.

## Step 1: download the kit

In your web browser, go to https://github.com/ShowerThoughtAlchemist/agents-os. Click the green **Code** button, then **Download ZIP**. You don't need a GitHub account.

You should see: a file called `agents-os-main.zip` in your **Downloads** folder.
If nothing downloads: look at the top right of the browser for a download icon. In Edge, if it says the file was blocked, click **...** next to it, then **Keep**. In Chrome, click **Keep**.

## Step 2: unzip it

Open File Explorer (the folder icon on the taskbar) and click **Downloads** on the left. Right-click the `.zip` file, click **Extract All…**, then click **Extract**.

You should see: a new window with the unzipped folder. Open it (and any single folder inside it) until you see `agents-os-setup`, `quick-start`, `start-steps-windows` and the folders `agents`, `board`, `scripts`, `skills` and `templates`. Windows may hide the `.md` ending, so `agents-os-setup` is the same file as `agents-os-setup.md`.
If you don't see those: you may be one folder too high. Double-click the only folder you see and look again.

## Step 3: connect your connectors

Connectors let Claude read your Google files, email, calendar and other tools. Connect **Google Drive** (everyone needs it), then any others you use in your job: Google Docs, Google Sheets, Google Calendar, Gmail, Shopify. Leave Google Slides for now.

For each one:
1. In the Claude app, stay out of the **Code** tab. In the left sidebar, click **Customize**, then **Connectors**. (If the sidebar shows **Plugins** instead, click **Plugins**.)
2. If you see **Discover**, click it. Type the connector's name in the search box.
3. Click the connector, then **Connect to Claude** (or **Connect**, or **Add**, whichever you see).
4. A page opens in your web browser. Sign in with your work account and click **Allow**.
5. Back in the Claude app, check it: start a new chat, click **+** in the message box, check the connector's switch is on under **Connectors**, and ask a question only it can answer, for example "What files did I work on this week?" for Drive or "What meetings do I have tomorrow?" for Calendar. If Claude asks for permission, click **Allow once**.

You should see: each connector under your connectors with no **Connect** button, and a sensible answer to each check question.
If you see **Request** instead of **Connect**: the Claude Owner hasn't added that connector for the team yet. Click **Request**, tell the Owner, and carry on with the others. If a Google connector says "Access blocked", your Google admin has to allow Claude first; ask IT. If Shopify says you lack permission, ask whoever manages the Shopify store. You can add any connector later. If your main work tool (for example your helpdesk) isn't in the list, tell your CoS in Step 12.

More detail on each connector is in `agents-os-setup.md`, section "Connectors", if you want it.

## Step 4: make the agents-os folder

In File Explorer, click **This PC** on the left, then double-click the drive marked **(C:)** (it may be called Local Disk, Windows or OS). Right-click an empty space, click **New**, then **Folder**, type `agents-os` and press Enter.

You should see: a folder called `agents-os` on the (C:) drive.
If Windows won't let you make a folder there: ask IT. Don't use another place unless IT says you must; if you do, tell your CoS the folder's full path in Step 9 by changing `C:\agents-os` in both places in the prompt.

## Step 5: put the kit in it

Go back to the unzipped folder from Step 2 (where you see `agents-os-setup`). Press **Ctrl+A** to select everything, then **Ctrl+C** to copy. Open `C:\agents-os` and press **Ctrl+V** to paste.

You should see, directly inside `C:\agents-os`: `agents-os-setup`, `quick-start`, `start-steps-windows`, and the folders `agents`, `board`, `scripts`, `skills` and `templates`.
If they landed one folder deeper: open that inner folder, press **Ctrl+A**, then **Ctrl+X** to cut, go back up to `C:\agents-os`, press **Ctrl+V**, and delete the now-empty inner folder.

## Step 6: turn on the Drive backup

1. Click the Google Drive icon in the system tray (bottom right; click **^** if it's hidden).
2. Click the gear (**Settings**), then **Preferences**.
3. On the left, click **Folders from your computer**.
4. Click **Add folder**. In the window that opens, click **This PC**, then the **(C:)** drive, click `agents-os` once, and click **Select Folder**.
5. Tick **Sync with Google Drive**, click **Done**, then **Save**.

You should see: `agents-os` listed under "Folders from your computer". Click the Drive icon again: the **Sync status** panel shows files syncing, then nothing left to sync.
If there is no **Add folder** button: your Google admin may have turned off syncing folders from your computer. Ask IT. You can carry on meanwhile; your CoS will check this again.

## Step 7: open a Code session on the folder

A **session** is one conversation with Claude, tied to one folder on your laptop.

1. In the Claude app, click the **Code** tab at the top.
2. Under the message box is a row of controls. Click the first one (it says where the session runs) and pick the top entry under **Local**.
3. Click the folder control next to it, then **Open folder…**. Click **This PC**, then the **(C:)** drive, click `agents-os` once, and click **Select Folder**.
4. In the same row, click the permission mode and pick **Auto**. Auto means Claude takes safe steps without asking you and still asks before risky ones.
5. If you also see a model name in that row (for example "Opus" or "Sonnet"), click it and pick **Opus**; if it offers an effort level, pick **High**. If you don't see one, skip this; your CoS will set it.

You should see: `agents-os` as the session's folder, and **Auto** as the mode.
If **Auto** isn't offered: pick **Accept edits** (Claude may edit files in this folder without asking, and asks for everything else). Never pick **Bypass permissions**: Claude would then do anything without asking you. If the app asks whether you trust this folder, say yes: it's your own folder.

## When Claude asks permission

From now on, Claude will sometimes stop and ask before it does something, with buttons such as **Allow once**, **Always allow** and **Deny**. Read the line above the buttons.
- Reading or changing files inside `C:\agents-os`: **Allow once** is safe.
- Installing something, sending, posting, sharing or deleting: check it matches what your CoS told you it would do. If unsure, click **Deny** and ask your CoS why.
- Never click **Always allow** for sending email, posting messages, or sharing files.

## Step 8: choose your CoS's name

Pick a short, unusual first name for your chief of staff, one that won't clash with a colleague's name in your email or chat. Write it down. Choose carefully: it becomes the name of your CoS's folder and can't easily be changed later.

## Step 9: paste the start prompt

Copy only the three paragraphs inside the box below (not the lines above or below it). Click in the message box of your new session and press **Ctrl+V**. Then double-click the `______` in the message box and type your CoS's name. Press **Enter**.

```
Your name is ______. You are the chief of staff of agents-os.

Read C:\agents-os\agents-os-setup.md in full. It is your whole brief. Follow it in order: Phase 0 preflight first, then the Phase 1 questions all in one message, then wait for my answers.

If this session was not opened on C:\agents-os, or the file is not there, stop and say so.
```

You should see: Claude reading files (short grey lines about the files it opens), then a preflight report: a short list of checks. Some of it is technical; your CoS will only ask you yes-or-no things from it.
If it says the session was not opened on `C:\agents-os`: click **+ New** at the top of the sidebar (or press **Ctrl+N**) and do Step 7 again.

## Step 10: let it install Git and Python

The preflight will probably ask to install Git and Python. Say yes. A Windows box may ask "Do you want to allow this app to make changes to your device?": click **Yes**.
Then your CoS asks you to restart the Claude app:
1. Click **^** in the system tray if needed, right-click the Claude icon, and click **Quit**. (Clicking the X on the window only hides it.)
2. Open **Claude** from the Start menu.
3. Click your session in the sidebar on the left and type `resume`, then press Enter.

You should see: your CoS carrying on where it stopped.
If the Windows box asks for an administrator name or password you don't have: click **No** and tell your CoS. It will give you a one-line message to send IT. Carry on once IT has installed them. You may be asked to restart the app once more later in setup; do it the same way.

## Step 11: name the session

After your CoS's first reply, click the session's title at the top of the window. Type (your CoS's name) - Chief of Staff, for example `Nova - Chief of Staff`, and press Enter.

You should see: the new name at the top and in the sidebar.
If the title can't be clicked yet: wait for the next reply and try again. The name matters: other sessions find your CoS by it.

## Step 12: answer the questions

Your CoS explains lanes, roles and skills, then asks its questions in one message, labelled Q1, Q2 and so on, each with a suggested answer ("Default").
- Answer by number, for example "Q1: Sam. Short and plain, please."
- Press **Shift+Enter** for a new line. **Enter** sends the message.
- You can answer in several messages, and "Default" is a fine answer for anything you're unsure of.

After that, your CoS proposes your first lanes and asks a few more questions. Then it builds.

## What comes after

Your CoS tells you when each of these is needed and what to click. You don't need to remember them now.
- **Approving its plans.** Before it builds, it shows you what it will create and asks for your OK.
- **One more app restart**, so its safety rules load.
- **The board.** A page that shows what every agent is doing. You open it in the app's **Browser pane** (a web page panel inside the app), from its **Dev servers** menu, by picking `board`.
- **Two background tasks** it sets up with your OK: an hourly check that no agent is stuck, and a weekly tidy-up. They only run while the Claude app is open and your laptop is awake, so your CoS will ask to turn on "Keep computer awake". If a background task asks whether it may send a message to your CoS, click **Always allow**: it only messages your own agent sessions, never email or chat.
- **Opening your first lane.** A lane is a second session for one part of your job. You'll open it on its own folder (like Step 7), name it (like Step 11), and paste a first message your CoS gives you. If the app lets you pin sessions in the sidebar, pin it.
- **After an app restart**, your lanes don't come back on their own: open each one again from the sidebar, and say yes if the app asks whether you trust the folder.
- **A recovery test.** Your CoS may ask you to close a lane's session part-way through a task, to prove it can pick up where it left off.

If you see a message that your usage limit is reached: wait until the time it shows, then type `resume` to your CoS. It restarts the lanes that stopped.

If you get stuck at any point, tell your CoS what you see. It will say what to click.

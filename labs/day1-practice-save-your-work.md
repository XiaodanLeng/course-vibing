# Practice: Try a Dry Run and Save Your Work

**Day 1, Hours 2 to 4 after lunch** · About 2 hours · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 2: Write a practice rename script](#prompt-2)

## Why This Matters Before Day 2

Tomorrow your AI assistant starts writing scripts that change your course. Before that happens, you need two skills. The first is reading a dry run, so you know what a script will do before it does it. The second is saving your work so it is still there tomorrow morning.

Neither one needs programming experience. You never have to read the code itself. The dry run tells you in plain words what the script would change.

## Key Takeaways

- Every script this week runs as a **dry run** first and only changes Canvas when you add **--confirm**. You check the dry run, not the code.
- A **dry run** prints what would happen and changes nothing.
- **Commit** takes a snapshot of your work. **Push** sends that snapshot to GitHub.
- A Codespace is a workspace, not storage. **If it isn't pushed, it isn't saved.**

## How It Works

### Reading a dry run

Every script the AI writes for you this week works the same way. Run it on its own, and it does a dry run: it prints what it would change, such as "Would rename 'Week 6 overview' to 'Week 6 Overview'," and stops. Run it again with `--confirm` at the end, and only then does it send the change to Canvas.

When you read a dry run, ask two questions: did it find the right thing, and is the change what you asked for? If either answer is no, tell your AI assistant what you saw and dry run again.

One thing to know about the code: your token is never in it. Scripts read it from your Codespaces secrets. If you ever see an actual token typed into a script, stop: that is a security problem.

### How to ask for a script

Your AI assistant has never seen your Codespace, so every request for a script needs four things:

1. **Attach `canvas_template.py`.** It shows the AI how your scripts connect to Canvas, so the new script connects the same way.
2. **Say exactly what to change**, in plain words: which page, assignment, or module, and what should be different.
3. **Ask for a dry run by default**, so the script shows you the change and stops.
4. **Ask for `--confirm`** as the only way to make the change in Canvas.

When a script creates something new, also ask for it to be created unpublished, so you can check it in Canvas before students see it.

After your first few scripts, there is a shortcut. Attach a script that already works and say "follow the same pattern." A new chat does not remember your earlier ones, so the attached script is how the AI learns the pattern.

### Saving your work

Every file you create or change lives in your Codespace until you save it to your repo. GitHub deletes Codespaces that sit unused for a while, and anything not pushed goes with them. The fix takes about ten seconds: commit, then push.

![Diagram of commit and push: you edit a file in the Codespace, commit a snapshot, push it to GitHub, and it is saved in the repo.](../images/day1/2026-12-09-cv-d1-save_en.png)

<details>
<summary>Diagram description</summary>

Three cards connected by arrows. Left, Codespace: you edit a file; changes live only in this Codespace, and if the Codespace is deleted, unsaved work goes with it. Middle, highlighted: 1, Commit, take a snapshot with a short note like "Add rename script," using git commit -m; 2, Push, send the snapshot to GitHub, using git push. Right, green, GitHub repo: saved for good; your scripts stay in the repo between sessions, and you can open a new Codespace any time and find them there. A note below: you can also use the Source Control panel in the Codespace sidebar to commit and push without typing commands; one Codespace per class keeps things tidy. Caption: A Codespace is a workspace, not storage. If it isn't pushed, it isn't saved.

</details>

## Worked Example

Here is what a dry run of a rename script might print:

```
Run started: 2026-12-15 14:32:10
Current page title: Week 6 overview
New title: Week 6 Overview
DRY RUN: nothing will change in Canvas.
Found page: "Week 6 overview"
Would rename it to: "Week 6 Overview"
Run again with --confirm to apply this change.
```

And the same script with `--confirm`:

```
Run started: 2026-12-15 14:35:41
Current page title: Week 6 overview
New title: Week 6 Overview
Renamed "Week 6 overview" to "Week 6 Overview".
```

The dry run told you exactly which page it found and what it would do. If it had found the wrong page, you would fix the request and dry run again, with nothing changed in your course.

## Steps

### Try a dry run and save your work (Hours 2 and 3)

1. Open the **Source Control** panel on the left side of your Codespace.
2. In the Explorer, right click `canvas_template.py` and choose **Download**. Attach it in your AI chat, then paste this prompt. (If your AI tool won't take a `.py` file, open `canvas_template.py`, copy everything, and paste it into the chat above the prompt.)

<a name="prompt-2"></a>

<details>
<summary>Prompt 2: Write a practice rename script</summary>

```
I attached canvas_template.py, which connects to my Canvas course.
Write a new Python script called rename_page.py that renames one page in my course.

1. Connect to Canvas the same way canvas_template.py does.
2. When the script runs, ask me for the current page title and the new title.
3. By default, do a dry run: show me the page you found and the change you would
   make, then stop without changing anything.
4. Only change Canvas when I add --confirm at the end of the command.
```

</details>

3. Copy only the code: use the **Copy** button on the code block in the AI's answer. In the Explorer, create a new file named `rename_page.py` and paste it in. If the AI also tells you to install something or create a `.env` file, skip it. Your Codespace already handles both.
4. Run a dry run:

   ```
   python rename_page.py
   ```

   When it asks, type the title of a real page in your sandbox course, then the new title.

5. Read the output. Did it find the right page, and is the new title what you asked for?
6. In **Source Control**, type a short message such as "Add rename practice script," click **Commit**, then click **Sync Changes** (or **Push**).
7. Open your repo on GitHub in another tab and confirm `rename_page.py` is there.

Running it for real is up to you: `python rename_page.py --confirm`. On a sandbox course, it is a safe first real change.

### Open lab (Hour 4)

- **Still connecting or exporting?** This is your time to finish Labs 1 and 2 with help.
- **All set?** Try a stretch task: attach `rename_page.py`, ask your AI assistant for a script that lists every unpublished page in your course, and say "follow the same pattern." Run it and commit it. Or start drafting tomorrow's prompt for your gap.

## On the Job

Make "commit and push" the last thing you do in every session, the way you would save a document before closing it. Use one Codespace per class you work on, and name your commits so future you knows what changed: "Fix Week 6 headings" says more than "update."

## Common Misconceptions

- **"I have to understand every line of a script before running it."** You need to understand what it will change. The dry run shows you that in plain words.
- **"Commit means it is saved on GitHub."** Commit saves a snapshot inside the Codespace. Push is what sends it to GitHub. Do both.
- **"If my Codespace is deleted, my work is gone."** Only the work you did not push. Everything you pushed is in your repo, ready for a new Codespace.

## Try It

<details>
<summary>A script prints "Would delete 14 pages" on a dry run, but you only expected to change one page. What should you do?</summary>

Stop and don't run it with --confirm. Tell your AI assistant exactly what the dry run printed and what you expected, then dry run the new version. The dry run just did its job.

</details>

<details>
<summary>You committed your script but didn't push. Then your Codespace was deleted. Is the script on GitHub?</summary>

No. The commit was only in the deleted Codespace. Push after every commit, or use Sync Changes, which does both.

</details>

**Before you leave today:** fill out the exit ticket, and have your gap, your export, and your college's academic calendar for next term ready for Day 2.

# Lab 3b: Close Your Gap

**Day 2, Hour 3** · About 45 minutes, then show and tell · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 4: Close my gap](#prompt-4)

## From Gap to Fix

Yesterday you picked one gap in your course. Maybe a week has no overview page, a quiz is missing, or the module names don't match. This lab closes it, on your own this time, with the same routine we just ran together.

You also get the shortcut that makes every script after this one faster. Instead of writing every rule again, you attach `semantic_html.py`, a script that already works in your course, and ask the AI to follow the same pattern.

## Key Takeaways

- Attach your **course export** and **semantic_html.py**, name **your gap**, and say **"follow the same pattern."** The AI copies the connection, the dry run, `--confirm`, and the log from it.
- Some gaps mean **something new** and some mean **a change** to what is already there. The prompt covers both.
- Anything new is created **unpublished**. For changes, the dry run shows **the before and the after**.
- Your log for this script goes to `run_outputs/close_gap_log.txt`.
- **Sandbox first**, read the dry run, then run `--confirm` once.

## How It Works

Your semantic_html.py already connects to Canvas, runs a dry run by default, waits for `--confirm`, and writes a log. When you attach it, the AI can see all of that and build the new script the same way. Your request only has to say what is different this time: your gap.

Your gap decides what the script does. A missing page or quiz means creating something new, and new items arrive unpublished, so students see nothing until you publish them. Inconsistent names mean changing items that already exist, and those changes show up right away on anything already published. That is why the dry run shows the before and the after, and one more reason to start in your sandbox.

![Diagram of the revise loop: ask, dry run, ask for a change and dry run again, then run --confirm once.](../images/day2/2026-12-12-cv-d2-revise_en.png)

<details>
<summary>Diagram description</summary>

Four numbered cards in a row. 1, Ask: your gap, your course export, and semantic_html.py in one request. 2, highlighted, Dry run: read what it would create or change, with two questions: right thing, and right change. 3, Ask for a change: not right? Tell the AI exactly what to change, replace the script, and dry run again. A dashed arrow from card 3 back to card 2 is labeled dry run again. 4, green, --confirm, once: right on both? Run it once for real; anything new arrives unpublished. A green arrow labeled right on both runs from card 2 over card 3 to card 4. Below the row: 5, Check it in Canvas: look at it the way a student would, publish anything new when you are happy with it, then commit and sync. Caption: Revise as many times as you need. Nothing reaches Canvas until --confirm, and you run it once.

</details>

## Worked Example

An instructor's gap was a missing Week 6 overview page. Their dry run:

```
DRY RUN: nothing will change in Canvas.
Course: BUS 110 Sandbox (234567)
Would create a page (unpublished):
  Title: Week 6 Overview
  Module: Week 6: Budgets
  Content: 3 headings, 1 list, links to the Week 6 Lab and Quiz
Full details: run_outputs/close_gap_log.txt
Run again with --confirm to create it.
```

They checked the course name and the title, opened the log to read the full page, asked the AI to make the due date Sunday, and dry ran again. Then they ran it once with `--confirm` and found the page in Week 6, unpublished.

## Steps

### Ask for the fix (10 minutes)

1. Start a new chat in your AI assistant.
2. Attach your course export from this morning and `semantic_html.py`. (Download `semantic_html.py` from the Explorer, the same way you download an export.)
3. Copy this prompt, fill in your gap, and send it:

<a name="prompt-4"></a>

<details>
<summary>Prompt 4: Close my gap</summary>

```
I attached my Canvas course export and semantic_html.py, a script that
already works in my course.
The gap I want to close: [your gap from Day 1].

Suggest the simplest way to close it, then build it. Match the names and
style already in my course export.

Then write a Python script called close_gap.py that makes the change.
Follow the same pattern as semantic_html.py:
1. Connect to Canvas the same way, and print the course name and ID first.
2. Use only canvasapi, python-dotenv, and Python's standard library.
3. By default, do a dry run: show me everything you would create, and for
   anything you would change, the before and the after. Then stop.
4. Only change Canvas when I add --confirm. Create anything new unpublished.
5. If something it would create already exists with the same title,
   report it instead of making a second copy.
6. Save everything the script prints to run_outputs/close_gap_log.txt.
   Start the log with the date, the time, and DRY RUN or LIVE, and include
   the full error if it crashes.
7. Give me the whole script in one code block, never a shortened version.
```

</details>

If your gap is an assignment, add a line with the points and the due date, such as "20 points, due Sunday at 11:59 PM Eastern."

### Save the script (5 minutes)

1. Copy only the code into a new file named `close_gap.py`.
2. Told to install something or create a `.env` file? Skip it, and tell the AI nothing else is installed.

### Dry run, revise, and make the change (25 minutes)

1. Check that your `COURSE_ID` secret is your sandbox course.
2. Dry run it: `python close_gap.py`
3. Right thing, right change? Open `run_outputs/close_gap_log.txt` for the full details.
4. Something to change? Tell the AI exactly what, such as "make it due Sunday" or "leave Week 7 alone." Replace the code and dry run again.
5. When it is right, run it once: `python close_gap.py --confirm`
6. Check it in Canvas the way a student would. Publish anything new when you are happy with it.
7. Commit and sync.

### Show and tell (15 minutes)

Two or three volunteers share their screen: the gap, the dry run, and what landed in Canvas. Have your dry run or your Canvas page ready in case you get picked.

## On the Job

"Follow the same pattern" is how this scales. Keep the scripts that work, with names that say what they do, and attach one whenever you ask for something similar. After a few weeks your repo is a small library of fixes you trust, and each new request gets shorter.

## Common Misconceptions

- **"My gap has to be a new page."** Any gap works: something missing, something named wrong, something hard to find.
- **"Attaching semantic_html.py means the AI will just repeat it."** It copies the pattern, meaning the connection, the dry run, `--confirm`, and the log, and builds whatever you ask for this time.
- **"--confirm publishes it to students."** Anything new is created unpublished. Changes to existing items, though, show up right away if those items are already published.
- **"Dates will come out right on their own."** Say the due date and your time zone, then check them in the dry run.

## Try It

<details>
<summary>Your gap was a missing overview page, but the dry run also says it would rename two other pages. What do you do?</summary>

Don't run it with --confirm. Tell the AI you only want the new page and nothing else changed, save the new script, and dry run again. The dry run just caught something you didn't ask for.

</details>

<details>
<summary>The dry run shows your assignment due on Saturday at 11:59 PM, but you asked for Sunday. What happened?</summary>

Most likely the time zone. Tell the AI the due date again with your time zone, such as "Sunday at 11:59 PM Eastern," replace the code, and dry run again before you run it with --confirm.

</details>

**Next:** [Automation Lab: One Change, Many Items](day2-automation-lab.md)

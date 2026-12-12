# Lab 3b: Build a Second Piece

**Day 2, Hour 3** · About 45 minutes, then show and tell · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 4: Build a second piece](#prompt-4)

## The Second Time Is Faster

In Lab 3a you wrote a full request, read a dry run, maybe revised it once or twice, and made a real change in your sandbox. This lab runs the same loop again, with less help from this page. That is on purpose: the second time is when the routine starts to feel like yours.

You also get to try the shortcut from Day 1. Instead of writing all four rules again, you attach a script that already works and ask the AI to follow the same pattern.

## Key Takeaways

- Pick **one more piece**: the assignment that goes with your fix, another gap from your audit, or the same fix for another week.
- Attach **close_gap.py** from Lab 3a and say **"follow the same pattern."** The AI copies the connection, the dry run, and `--confirm` from it.
- The same rules still apply: **sandbox first**, read the **dry run**, run `--confirm` **once**.

## How It Works

Your close_gap.py already does everything the four rules ask for. When you attach it, the AI can see how your scripts connect to Canvas, how they show a dry run, and how they wait for `--confirm`. It builds the new script the same way, so your request only has to say what is different this time.

One thing to add when your second piece is an assignment: tell the AI the points and the due date, with your time zone. Canvas is strict about date formats, and the time zone keeps a Friday deadline from landing on Thursday night.

## Worked Example

An instructor's Lab 3a fix was a new Week 6 overview page. For the second piece, they asked for the Week 6 assignment the overview mentions:

```
DRY RUN: nothing will change in Canvas.
Would create an assignment (unpublished):
Name: Week 6 Lab: Build a Budget Spreadsheet
Points: 20
Due: Sunday, March 1, 2026 at 11:59 PM Eastern
Run again with --confirm to create it.
```

The points and the due date matched what they asked for, so they ran it once with `--confirm` and found the assignment in Canvas under Assignments, unpublished.

## Steps

### Pick your second piece (5 minutes)

Choose one, and write it in a sentence:

- The assignment, quiz, or discussion that goes with your Lab 3a fix
- Another gap from your Day 1 audit
- The same kind of fix for another week or module

### Ask for it (10 minutes)

1. In your AI assistant, start a new chat, or keep going in your Lab 3a chat if it is still open.
2. Attach your course export and `close_gap.py`. (Download `close_gap.py` from the Explorer, the same way you did with the template.)
3. Copy this prompt, fill in the blank, and send it:

<a name="prompt-4"></a>

<details>
<summary>Prompt 4: Build a second piece</summary>

```
I attached my Canvas course export and close_gap.py, a script that
already works in my course.
Now I want to: [your second piece].

Write a new script called second_piece.py. Follow the same pattern as
close_gap.py: connect to Canvas the same way, do a dry run by default that
shows everything new and the before and after for anything that changes,
only change Canvas when I add --confirm, and create anything new unpublished.
```

</details>

If your second piece is an assignment, add a line with the points and the due date, such as "20 points, due Sunday at 11:59 PM Eastern."

### Dry run, revise, and make the change (25 minutes)

1. Copy only the code into a new file named `second_piece.py`.
2. Dry run it: `python second_piece.py`
3. Right thing, right change? If not, tell the AI what to change, replace the code, and dry run again.
4. When it is right, run it once: `python second_piece.py --confirm`
5. Check it in Canvas, then commit and sync.

### Show and tell (15 minutes)

Two or three volunteers share their screen: the gap, the dry run, and what landed in Canvas. Have your dry run or your Canvas page ready in case you get picked.

## On the Job

"Follow the same pattern" is how this scales. Keep the scripts that work, with names that say what they do, and attach one whenever you ask for something similar. After a few weeks your repo is a small library of fixes you trust, and each new request gets shorter.

## Common Misconceptions

- **"Attaching an old script means the AI will just repeat it."** It copies the pattern, meaning the connection, the dry run, and `--confirm`, and builds whatever you ask for this time.
- **"I can skip the dry run now that I've done this once."** The dry run is the check, every time. A new request is a new script.
- **"Dates will come out right on their own."** Say the due date and your time zone. Then check them in the dry run.

## Try It

<details>
<summary>The dry run shows your assignment due on Saturday at 11:59 PM, but you asked for Sunday. What happened, and what do you do?</summary>

Most likely the time zone. Tell the AI the due date again with your time zone, such as "Sunday at 11:59 PM Eastern," replace the code, and dry run again before you run it with --confirm.

</details>

**Next:** [Automation Lab: One Change, Many Items](day2-automation-lab.md)

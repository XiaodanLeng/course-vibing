# Automation Lab: One Change, Many Items

**Day 2, Hours 4 and 5** · About 90 minutes · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 5: Shift dates](#prompt-5) · [Prompt 6: Find and replace](#prompt-6) · [Prompt 7: Fix what my review found](#prompt-7)

## The Work That Eats a Week

Every new term, someone moves 40 due dates by hand. Someone else fixes the same broken link on 12 pages, or writes alt text for 30 images one at a time. None of it is hard. It just takes forever, and it is easy to miss one.

That is what automation is for: one change, applied to many items at once. It is also where a mistake does the most damage, because a bad script can touch every page in your course in a few seconds. This morning's semantic HTML script touched many pages too, but you reviewed every change before it was written. An automation applies one rule to everything that matches, so this lab leans harder on the dry run and the count, and `--confirm` stays on your sandbox today.

## Key Takeaways

- An automation makes **one kind of change to many items**: dates, text, or accessibility fixes.
- Ask for a dry run that **lists every item** and **ends with a count**. Check the count before anything else.
- Read the dry run **line by line**, and spot check two or three items in Canvas.
- When something breaks, **attach the log** from `run_outputs/` to your AI chat with the script.
- For dates, attach your **college's academic calendar** so the AI plans around holidays and breaks.
- Run `--confirm` **only on your sandbox** today.

## How It Works

### When things break

Errors are normal, and most of them are short to fix. When a script fails, the terminal prints a block that starts with `Traceback`. The last line is the one that matters: it says what went wrong. Everything above it says where.

```
Traceback (most recent call last):
  File "shift_dates.py", line 42, in <module>
    assignment.edit(assignment={"due_at": new_date})
canvasapi.exceptions.BadRequest: due_at is invalid
```

You don't need to understand it, and you don't need to copy it. Your script saved the whole error to its log in `run_outputs/`. Attach the log and the script to your AI chat and ask for a fix. The [common errors](../handouts/common-errors.md) handout covers the ones you are most likely to see.

### What makes an automation different

Your close_gap.py changed one or two items, and your semantic_html.py made only the changes you approved in the review. An automation follows a rule across your whole course, so two things in the dry run matter more:

1. **The list.** Every item the script would change, with the before and the after.
2. **The count.** One line at the end, such as "Would change 14 assignments." If you expected 14 and it says 48, stop. Something matched that you didn't mean.

## Worked Example

An instructor wanted to move every due date in last spring's course to the fall term. They attached their college's fall calendar, so each week's work landed in the same week of the new term:

```
DRY RUN: nothing will change in Canvas.
Week 1 Lab      Before: Jan 18, 2026 11:59 PM   After: Aug 30, 2026 11:59 PM
Week 1 Quiz     Before: Jan 18, 2026 11:59 PM   After: Aug 30, 2026 11:59 PM
Week 2 Lab      Before: Jan 25, 2026 11:59 PM   After: Sep 6, 2026 11:59 PM
...
Needs your review:
  Week 14 Lab: the matching Sunday, Nov 29, falls during Thanksgiving break
Would change 13 assignments. 1 needs your review.
Run again with --confirm to apply these changes.
```

The course had 14 graded items: 13 placed and 1 flagged. They checked three new dates against the calendar, decided the Week 14 Lab should be due December 6, told the AI, and dry ran again before running it on their sandbox.

Why the calendar matters: adding the same number of days to every date only works when the two terms line up. Holidays, breaks, and terms of different lengths throw a flat shift off. With the calendar attached, the AI can place each week's work in the matching week and flag anything it can't place.

## Steps

### Watch the demo (Hour 4)

Your instructor runs three automations on a demo course: shifting dates to a new term, a find and replace across every page, and accessibility fixes across many pages. Watch the dry run in each one, especially the count.

### Pick one automation (5 minutes)

Choose the one closest to a real chore in your courses:

- **Shift dates** to a new term, using your college's academic calendar
- **Find and replace** text across every page, such as an old textbook edition or a broken link
- **Fix what your review found**: the images with no alt text and "click here" links from this morning, plus anything else in your accessibility report

### Ask for it (10 minutes)

1. Start a new chat in your AI assistant.
2. Attach your course export and `close_gap.py` from Lab 3b. Shifting dates? Also attach your college's academic calendar for the new term, as a PDF or a copy of the web page.
3. Copy the prompt for your automation, fill in the blanks, and send it.

<a name="prompt-5"></a>

<details>
<summary>Prompt 5: Shift dates to a new term</summary>

```
I attached my Canvas course export, close_gap.py (a script that already
works in my course), and my college's academic calendar for the new term.
Last term started on [date].
Write a script called shift_dates.py that moves every assignment due date
to the matching week of the new term, using the calendar. Keep the same
weekday and time of day, and avoid holidays and breaks.

Follow the same pattern as close_gap.py: print the course name and ID
first, use only what is already installed, dry run by default, and only
change Canvas when I add --confirm. In the dry run, list every assignment
with its due date before and after, list anything you could not place for
me to review, then end with the total number that would change.
Save everything it prints to run_outputs/shift_dates_log.txt, and give me
the whole script in one code block.
```

</details>

<a name="prompt-6"></a>

<details>
<summary>Prompt 6: Find and replace across every page</summary>

```
I attached my Canvas course export and close_gap.py, a script that already
works in my course.
Write a script called find_replace.py that replaces "[old text]" with
"[new text]" on every page in my course.

Follow the same pattern as close_gap.py: print the course name and ID
first, use only what is already installed, dry run by default, and only
change Canvas when I add --confirm. In the dry run, list every page that
would change and show the sentence before and after, then end with the
total number of pages that would change.
Save everything it prints to run_outputs/find_replace_log.txt, and give me
the whole script in one code block.
```

</details>

<a name="prompt-7"></a>

<details>
<summary>Prompt 7: Fix what my review found</summary>

```
I attached my Canvas course export and close_gap.py, a script that already
works in my course. This morning's review listed images with no alt text
and "click here" links. Here they are, plus anything else from my
accessibility report: [paste the list].

Write a script called fix_accessibility.py that fixes them. Suggest alt
text from each image's file name and the words around it, and rewrite each
"click here" link so it says where it goes. Change nothing else.

Follow the same pattern as close_gap.py: print the course name and ID
first, use only what is already installed, dry run by default, and only
change Canvas when I add --confirm. In the dry run, list every page with
each before and after, then end with the total number of changes.
Save everything it prints to run_outputs/fix_accessibility_log.txt, and
give me the whole script in one code block.
```

</details>

### Read the dry run (25 minutes)

1. Check that your `COURSE_ID` secret is your sandbox course.
2. Copy only the code into a new file with the name from your prompt, then dry run it, for example `python shift_dates.py`. The full details go to the log in `run_outputs/`.
3. **Check the count first.** Is it the number you expected?
4. Read every line. Does each before and after look right?
5. Open two or three of the listed items in Canvas and compare.
6. Anything off? Tell the AI exactly what you saw, or attach the log, then replace the code and dry run again.
7. Writing alt text? Read every description. AI can draft alt text, but you know what each image is for.

### Make the change on your sandbox (10 minutes)

1. Run it once for real, for example `python shift_dates.py --confirm`.
2. Check a few items in Canvas. For a bigger check, run the exporter again and ask your AI to compare the two exports.
3. Commit and sync.

## On the Job

On a live course, run every automation on your sandbox first. When the dry run and the result both look right there, change the `COURSE_ID` secret to the live course, restart your Codespace, dry run again, and only then run `--confirm`. Keep the scripts that work. Next term, attach the new calendar and your shift_dates.py, and ask for the same thing with "follow the same pattern."

## Common Misconceptions

- **"Automation is for people who code."** You never read the code today. You read the dry run, and you checked the count.
- **"If the count is close enough, it's fine."** A count you didn't expect is the most important line in the dry run. Find out why before you go on.
- **"I'll fix any mistakes by hand afterward."** A bulk mistake can touch every page. That is why it runs on your sandbox first.
- **"An error means I broke something."** Errors almost always happen before anything changes. Attach the log to your AI chat and try again.

## Try It

<details>
<summary>You expected your find and replace to change 12 weekly pages, but the dry run says 48. What do you do?</summary>

Stop. Read the list to see which pages you didn't expect. The old text probably appears somewhere you didn't mean, such as inside a longer phrase. Tell the AI exactly what to leave alone, replace the code, and dry run again until the count is 12.

</details>

<details>
<summary>Your script fails, and the last line of the error says "Not Found." Where do you start?</summary>

Attach the log from run_outputs and the script to your AI chat. "Not Found" usually means the script is looking for a page or assignment by a name that doesn't match exactly, or the course ID is wrong.

</details>

**Next:** the [security checklist](../handouts/security-checklist.md) and your [capstone plan](../handouts/capstone-plan-template.md)

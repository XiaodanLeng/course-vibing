# Capstone: One Real Fix

**Day 3, Hours 1 to 6** · Build, check, and show one real improvement to your course · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 8: Follow the same pattern](#prompt-8) · [Prompt 9: Verify my change](#prompt-9)

## Your Course, Your Fix

Two days ago you exported your course and picked a gap. Yesterday you built fixes and ran an automation on your sandbox. Today you put it together: one real improvement to a course you teach, built with the same routine, checked against a fresh export, and shown to the group.

Keep it small. A capstone you finish and verify beats a big one you run out of time for. The [capstone plan](../handouts/capstone-plan-template.md) you wrote yesterday is your scope, already approved.

## Key Takeaways

- **Sandbox first.** Build and dry run on your sandbox.
- **Always dry run.** Every script, every time, before `--confirm`.
- **Run the security checklist** before every `--confirm`.
- **Verify.** Export before and after, and let the AI tell you exactly what changed, including anything you didn't plan.

## How It Works

Today uses everything from the last two days, in one routine:

1. **Ask:** your plan, your course export, and a script that already works, with "follow the same pattern."
2. **Dry run and revise** on your sandbox until the result is right.
3. **Export, then confirm:** take a fresh export as your before picture, run the security checklist, then run `--confirm` once.
4. **Verify:** export again and ask the AI to compare the two.

The verify step is new. A dry run tells you what a script plans to do. Comparing a before and an after export tells you what it actually did. If the two don't match, you find out today, not when a student emails you.

## Worked Example

An instructor's capstone was "add an overview page to every week that doesn't have one." After running it on their sandbox, they compared the exports:

```
Changes between the two exports:
- 3 new pages: Week 4 Overview, Week 6 Overview, Week 7 Overview.
  All three are unpublished and placed in the right modules.
- Nothing else changed.

Unplanned changes: none.
```

That last line is the one to look for.

## Steps

### Hour 1: Plan and start building

1. Post your approved plan in the chat, in one or two sentences.
2. Start a new chat in your AI assistant. Attach your course export and a script that already works, such as `close_gap.py`.
3. Say what you want to build, then add this:

<a name="prompt-8"></a>

<details>
<summary>Prompt 8: Follow the same pattern</summary>

```
Follow the same pattern as the attached script: connect to Canvas the same way,
do a dry run by default, and only change Canvas when I add --confirm.
Create anything new unpublished. If the script changes more than one item, end
the dry run with the total number of items that would change.
```

</details>

4. Save the script with a name that says what it does, such as `add_overviews.py`.

### Hour 2: Keep building, then a status round

1. Check that your `COURSE_ID` secret is your sandbox course, then dry run.
2. Revise until the dry run is right.
3. Status round: post **green** (on track), **yellow** (slow but moving), or **red** (stuck) in the chat. Red and yellow get help first.

### Hour 3: Get the dry run ready to serve

Read the dry run as if a student would see the result tomorrow. Check the count, read every line, and spot check two or three items in Canvas. When you would put it in front of students, you are ready for after lunch.

### Hour 4: Confirm and verify

1. **Before picture:** run `python canvas_course_json_exporter.py` and download the new export.
2. Run the [security checklist](../handouts/security-checklist.md).
3. Run your script once with `--confirm`.
4. **After picture:** run the exporter again and download the second export.
5. Start a new chat, attach both exports, and send this:

<a name="prompt-9"></a>

<details>
<summary>Prompt 9: Verify my change</summary>

```
Here are two exports of my Canvas course, one from before my changes and one
from after. List exactly what changed, and tell me if anything changed that
I did not plan for.
```

</details>

6. Fixed accessibility issues? Rerun your accessibility report too, and note the new count.
7. Commit and sync.

### Hour 5: Fix, finish, and get ready to show it

1. Fix anything the verify step caught, and dry run again.
2. Commit and sync your final script.
3. Add your name, your college, and a one or two sentence description of your capstone to the [shared capstone document](https://docs.google.com/document/d/1Iq3vRK8nizS_SxThZ1LjGB5gJjSrZ6WmAlRXCiQvVIo/edit?usp=sharing), also linked on the Engagez track page. Your repo and your scripts stay private.
4. Get your three minute showcase ready:
   - **The problem** in your course
   - **What you built**, shown in Canvas or in your dry run
   - **What you would do next**

### Hours 6 and 7: Showcase

Three minutes each, sharing your screen. Have Canvas and your terminal open before your turn.

## On the Job

The capstone routine is the one to keep: plan, ask with a working script attached, dry run on the sandbox, export before, confirm, export after, verify. Ten minutes of checking is what makes it safe to change a live course in seconds.

## Common Misconceptions

- **"A bigger capstone is a better capstone."** A small one that is finished and verified is better than a big one that isn't.
- **"The dry run already checked it, so verifying is extra."** The dry run shows the plan. The before and after exports show what actually happened. You want both.

## Try It

<details>
<summary>The verify step says your script created the three new pages you planned, but it also changed the due date on one assignment. What do you do?</summary>

Stop before you go anywhere near your real course. Fix the due date in your sandbox, then ask the AI why the script touched that assignment. Tell it to leave everything else alone, dry run again, and verify again. That is exactly the kind of surprise the verify step is for.

</details>

**Next:** [Keeping Your Courses Current](day3-keeping-courses-current.md)

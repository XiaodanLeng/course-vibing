# Lab 3a: Build Your Fix

**Day 2, Hour 2** · About 50 minutes, with a break in the middle · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 3: Build a fix for my gap](#prompt-3)

## From Gap to Fix

Yesterday you picked one gap in your course. Maybe a week has no overview page, a quiz is missing, the module names don't match, or the accessibility report flagged images with no alt text. On a normal week, closing that gap means clicking through the Canvas editor, matching the names you used everywhere else, and hoping you didn't miss anything.

Today you hand the first draft to your AI assistant. It reads your course export, so it already knows your module names and your style. It suggests the simplest fix, builds it, and writes a script that can make the change. You preview the change, ask for anything you don't like, and only then send it to Canvas.

## Key Takeaways

- A good request names **your gap**, attaches **your course export** so the AI matches your course, and attaches **canvas_template.py** so the script connects the right way.
- Work in your **sandbox**. Some fixes create something new and some change what is already there, and a sandbox makes both safe to try.
- The dry run shows **everything new**, and **the before and the after** for anything that would change.
- Anything new is created **unpublished**. You publish it yourself in Canvas when you are happy with it.
- Run `--confirm` **once**. Running it again can make a second copy.

## How It Works

This is the same pattern you used yesterday with the rename script, with one new piece: the course export. Yesterday's audit already showed the AI your whole course. Attaching the export again today lets it build a fix that fits: the same week names, the same tone, and links to things that actually exist.

Your gap decides what the script does. A missing page or quiz means creating something new. Inconsistent names or missing alt text means changing items that already exist. The prompt below covers both, so you don't have to know the answer before you ask.

Either way, the script follows the four rules from yesterday. It connects the same way canvas_template.py does, does a dry run by default, changes Canvas only with `--confirm`, and creates anything new unpublished. For changes to existing items, the dry run shows the before and the after, because there is no unpublished safety net for those. That is one more reason to start in your sandbox.

![Diagram of the revise loop: ask, dry run, ask for a change and dry run again, then run --confirm once.](../images/day2/2026-12-12-cv-d2-revise_en.png)

<details>
<summary>Diagram description</summary>

Four numbered cards in a row. 1, Ask: your gap, your course export, and canvas_template.py in one request. 2, highlighted, Dry run: read what it would create or change, with two questions: right thing, and right change. 3, Ask for a change: not right? Tell the AI exactly what to change, replace the script, and dry run again. A dashed arrow from card 3 back to card 2 is labeled dry run again. 4, green, --confirm, once: right on both? Run it once for real; anything new arrives unpublished. A green arrow labeled right on both runs from card 2 over card 3 to card 4. Below the row: 5, Check it in Canvas: look at it the way a student would, publish anything new when you are happy with it, then commit and sync. Caption: Revise as many times as you need. Nothing reaches Canvas until --confirm, and you run it once.

</details>

## Worked Example

Here is a dry run for a made up course whose gap was "Weeks 5 to 7 use lowercase overview":

```
DRY RUN: nothing will change in Canvas.
Would change 3 pages:
  Before: Week 5 overview   After: Week 5 Overview
  Before: Week 6 overview   After: Week 6 Overview
  Before: Week 7 overview   After: Week 7 Overview
Run again with --confirm to apply these changes.
```

The instructor checked the list against the course: three pages, the right three, and nothing else. They ran it with `--confirm`. Another instructor's gap was a missing Week 6 overview, and their dry run showed one new page, unpublished, with its title and content.

## Steps

### Ask for the fix (10 minutes)

1. Start a new chat in your AI assistant.
2. Attach your course export from Day 1 and `canvas_template.py`. (If your AI tool won't take a `.py` file, open `canvas_template.py`, copy everything, and paste it into the chat above the prompt.)
3. Copy this prompt, fill in the two blanks, and send it:

<a name="prompt-3"></a>

<details>
<summary>Prompt 3: Build a fix for my gap</summary>

```
I teach [your course] at a community college. I attached my Canvas course
export and canvas_template.py, which connects to my Canvas course.
The gap I want to close: [your gap from Day 1].

Suggest the simplest way to close it, then build it. Match the names and
style already in my course export.

Then write a Python script called close_gap.py that makes the change in my
course.
1. Connect to Canvas the same way canvas_template.py does.
2. By default, do a dry run: show me everything you would create, and for
   anything you would change, show me the before and the after. Then stop
   without changing anything.
3. Only change Canvas when I add --confirm at the end of the command.
4. Create anything new unpublished.
```

</details>

### Save the script (5 minutes)

1. Copy only the code: use the **Copy** button on the code block in the AI's answer.
2. In the Explorer, create a new file named `close_gap.py` and paste it in.
3. If the AI also tells you to install something or create a `.env` file, skip it. Your Codespace already handles both.

### Dry run and revise (20 minutes)

1. Check that your `COURSE_ID` secret is your sandbox course.
2. In the terminal, type:

   ```
   python close_gap.py
   ```

3. Read the output and ask the same two questions as yesterday: is it the right thing, and is the change what you asked for? For changes, check that it touches only the items you expected.
4. Something to change? Tell the AI exactly what, for example "make the activity due Sunday" or "leave Week 7 alone." Replace everything in `close_gap.py` with the new code, save it, and dry run again.
5. Repeat until the dry run is something you would put in front of students.

### Make the change (5 minutes)

1. Run the script once for real:

   ```
   python close_gap.py --confirm
   ```

2. Open your course in Canvas and find what changed. Anything new is marked unpublished.
3. Look at it the way a student would. Publish anything new when you are happy with it, now or later.

### Save your work (5 minutes)

In **Source Control**, type a short message that names the fix, such as "Fix overview page names," click **Commit**, then click **Sync Changes**.

## On the Job

This is the routine for any gap: a request with your export attached, a dry run, a revision or two, then `--confirm`. New items land unpublished, so you can do the AI part on a busy afternoon and the final read when you have a quiet minute. For changes to a live course, try the script on your sandbox first, then change the `COURSE_ID` secret and run it on the real course.

## Common Misconceptions

- **"My gap has to be a new page."** Any gap works: something missing, something named wrong, something hard to read. The prompt asks the AI for the simplest fix.
- **"The AI's first draft should be ready to go."** It is a first draft. Expect to revise it once or twice, the same way you would edit a colleague's draft.
- **"If I don't like the result, I have to start over."** Tell the AI what to change. It keeps everything else.
- **"--confirm publishes it to students."** Anything new is created unpublished. Changes to existing items, though, show up right away if those items are already published, which is why the dry run shows the before and after.
- **"I can run --confirm again to update it."** Running a create script again makes a second copy. To change something that already exists, ask the AI for a script that updates it by its title.

## Try It

<details>
<summary>Your gap was a missing overview page, but the dry run also says it would rename two other pages. What do you do?</summary>

Don't run it with --confirm. Tell the AI you only want the new page and nothing else changed, save the new script, and dry run again. The dry run just caught something you didn't ask for.

</details>

<details>
<summary>You ran --confirm twice by accident, and now there are two copies of the page. How do you fix it?</summary>

Delete the extra copy in Canvas. Next time, run --confirm once, and if you need changes afterward, ask the AI to update the item by its title instead of creating a new one.

</details>

**Next:** [Lab 3b: Build a Second Piece](day2-lab3b-build-a-second-piece.md)

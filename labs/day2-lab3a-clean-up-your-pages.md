# Lab 3a: Clean Up Your Pages

**Day 2, Hours 1 and 2** · We do this one together, step by step · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 3a: Review my pages](#prompt-3a) · [Prompt 3b: Write the script](#prompt-3b)

## Every Page, Not Just One

Yesterday's accessibility report showed the same kinds of problems over and over: text that looks like a heading but isn't one, lists typed out line by line, and tables with no header row. Each one is small. Fixing them by hand means opening every page in the Canvas editor, one at a time.

This morning we fix them on every page at once, together. You run each step on your sandbox while I run it on my demo course, and you post a ✓ in the chat when you finish a step. If you fall behind, this page has every step, so you can catch up at your own pace.

## Key Takeaways

- **Semantic HTML** means each part of a page is marked up as what it is: a heading is a real heading, a list is a real list, and a table has real headers. Screen readers use that markup to move around a page.
- The AI does the thinking **in the chat**. It reads your pages in the export and lists every change **before** it writes any code.
- The script only carries out **those exact changes**. Each change is a before and after piece of HTML, and the script applies it only if the before piece is still on the page.
- Everything the script prints is saved to a **log file** in `run_outputs/`. When something goes wrong, attach the log to your AI chat instead of copying the terminal.
- Markup only, **never the words**. Images with no alt text and "click here" links get listed for later, not fixed.

## How It Works

This lab uses two prompts in the same chat. Prompt 3a asks for a review: the AI reads the HTML of your pages in the export and lists what it would change on each one. You read that list the same way you read a dry run. Prompt 3b then asks for a script that makes exactly those changes and nothing else.

Splitting it in two keeps the hard part, deciding what each piece of a page really is, in the chat where you can see it and push back. The script doesn't guess. It holds a list of exact before and after pieces, gets each page from Canvas when it runs, and swaps a piece only when it finds it there exactly.

That matching is also your safety net. If you edited a page after you exported it, the before piece won't match, so the script skips that change and tells you. If you run the script a second time, it finds the after pieces already there and reports them as already done.

The script also keeps a log. Every run writes everything the script printed to `run_outputs/semantic_html_log.txt`, starting with the date, the time, and whether it was a dry run. The terminal shows the summary, and the log keeps the details.

## Worked Example

Here is part of a review for a made up course:

```
Week 1 Overview
- "Learning Goals" is bold text: make it Heading 2
- "Readings" jumps from Heading 2 to Heading 4: make it Heading 3
- Three lines that start with "•": make them a bulleted list

Week 2 Overview
- Already clean

Course Schedule
- The table has no header row: make the first row headers

To fix yourself later
- Week 1 Overview: an image with no alt text (diagram1.png)
- Week 3 Readings: a link that says "click here"
```

And the dry run for the script built from that review:

```
DRY RUN: nothing will change in Canvas.
Course: BIO 101 Sandbox (123456)

Week 1 Overview: 3 changes
  "Learning Goals": bold text to Heading 2
  "Readings": Heading 4 to Heading 3
  3 lines to a bulleted list
Course Schedule: 1 change
  First table row to header cells

Already done: 0   Skipped: 0
Would make 4 changes on 2 pages.
Full details: run_outputs/semantic_html_log.txt
Run again with --confirm to apply these changes.
```

The instructor checked the course name first, then the count: 4 changes on 2 pages, the same as the review. They opened the log to see the full before and after HTML for Week 1 Overview, then ran it with `--confirm`.

## Steps

### Hour 1: The review and the script

**Export again (5 minutes)**

1. Open your Codespace. In the terminal, type:

   ```
   python canvas_course_json_exporter.py
   ```

2. In the **Explorer**, open `canvas_exports/`, right click the newest `.json` file, and choose **Download**. A fresh export includes anything you changed yesterday.

**Ask for the review (10 minutes)** ✓

1. Start a new chat in your AI assistant.
2. Attach the export you just downloaded and `canvas_template.py`. (If your AI tool won't take a `.py` file, open `canvas_template.py`, copy everything, and paste it into the chat above the prompt.)
3. Copy Prompt 3a. Keep one of the two lines at the top and delete the other. **On a free account, keep the two modules line.**
4. Send it, then post a ✓ in the chat.

<a name="prompt-3a"></a>

<details>
<summary>Prompt 3a: Review my pages</summary>

```
Check (keep one line, delete the other):
every page in my course
only the pages in my first two modules

I attached my Canvas course export and canvas_template.py, which connects
to my Canvas course. Go through the HTML of the pages above and list what
you would change to make it proper semantic HTML:
- Real headings that start at Heading 2 and never skip a level
- Real bulleted or numbered lists
- Real table headers

Change the markup only, never the words. List images with no alt text and
"click here" links separately, but don't fix those.

Give me one short list per page. If both lines at the top are still there,
use only the first two modules. Don't write any code yet.
```

</details>

**Read the review (10 minutes)** ✓

1. Read it page by page. Every change should be about markup: headings, lists, table headers.
2. Anything that would change your words? Tell the AI to leave it out.
3. A bold word inside a sentence turned into a heading? Tell the AI to leave it alone. Only lines that stand on their own as a title should become headings.
4. The answer stops partway, or skips pages? Start a new chat, keep the two modules line this time, and send Prompt 3a again.
5. Happy with the list? Post a ✓ in the chat.

**Ask for the script (10 minutes)** ✓

1. In the same chat, copy Prompt 3b and send it.

<a name="prompt-3b"></a>

<details>
<summary>Prompt 3b: Write the script</summary>

```
Now write a Python script called semantic_html.py that makes exactly the
changes you listed, and nothing else.

1. Connect to Canvas the same way canvas_template.py does. Print the
   course name and ID first so I can check it is my sandbox.
2. Use only canvasapi, python-dotenv, and Python's standard library.
   Nothing else is installed.
3. Store each change as an exact before and after piece of HTML for its
   page. When the script runs, get each page from Canvas and apply a
   change only if its before piece is there exactly. If the after piece
   is already there, report it as already done. If neither is there,
   skip it and report it.
4. By default, do a dry run: list each page and its changes, end with the
   total number of changes and pages, then stop.
5. Only change Canvas when I add --confirm at the end of the command.
6. Save everything the script prints to run_outputs/semantic_html_log.txt.
   Start the log with the date, the time, and DRY RUN or LIVE. If the
   script crashes, write the full error to the log too.
7. Give me the whole script in one code block, never a shortened version.
```

</details>

2. Copy only the code: use the **Copy** button on the code block in the AI's answer.
3. In the **Explorer**, create a new file named `semantic_html.py` and paste it in.
4. If the AI tells you to install something, such as `beautifulsoup4`, don't. Tell it: "Nothing else is installed. Use only canvasapi, python-dotenv, and Python's standard library." Then replace the code with the new version.
5. Post a ✓ in the chat.

### Hour 2: Dry run, log, and confirm

**Dry run (10 minutes)** ✓

1. Check that your `COURSE_ID` secret is your sandbox course.
2. In the terminal, type:

   ```
   python semantic_html.py
   ```

3. Read the first lines: is that your sandbox course name?
4. Read the last lines: does the count match the review?
5. Post a ✓ in the chat.

**Read the log (10 minutes)** ✓

1. In the **Explorer**, open `run_outputs/semantic_html_log.txt`.
2. Check the first line: the date and time should be from the run you just did.
3. Find one page and read its before and after. Same words, better markup?
4. Something wrong, an error, or a lot of skipped changes? Attach the log and `semantic_html.py` to your AI chat and say what you expected. Replace everything in `semantic_html.py` with the new code, save it, and dry run again.
5. Post a ✓ in the chat.

**Make the change (5 minutes)** ✓

1. Run it once for real:

   ```
   python semantic_html.py --confirm
   ```

2. Read the last line: the number of changes made should match the dry run.
3. Post a ✓ in the chat.

**Check it in Canvas (10 minutes)** ✓

1. Open one of the changed pages in Canvas. Look at it the way a student would.
2. Run your accessibility report again, the same one you shared yesterday, and compare the count.
3. Post your before and after count in the chat.

**Save your work (5 minutes)** ✓

In **Source Control**, type a short message such as "Semantic HTML on my pages," click **Commit**, then click **Sync Changes**. Your log in `run_outputs/` is saved with it.

**Done early?** Start [Lab 3b: Close Your Gap](day2-lab3b-close-your-gap.md), or help someone in your group.

## On the Job

To clean up a live course, start with its own export. The before pieces come from the pages the AI read, so a script built from your sandbox won't match your live course. Change the `COURSE_ID` secret to the live course, restart your Codespace, export it, and run Prompts 3a and 3b again in a new chat. Dry run, read the log, then `--confirm`.

## Common Misconceptions

- **"Semantic HTML changes my words."** It changes only the markup around them. A bold line that becomes a heading will take Canvas's heading style, so some pages look a little different, but the words stay the same.
- **"Skipped means it failed."** Skipped means the page didn't match what the AI saw in your export, so the script left it alone. That usually means the page changed after the export, or the AI copied a piece a little differently. Attach the log and ask why.
- **"I need to read the code."** Read the review, the dry run, and the log. Those tell you what the code will do.
- **"Running --confirm twice will make every change twice."** The second run finds the changes already made and reports them as already done.

## Try It

<details>
<summary>The review says it will change "Click here to submit" to "Submit your lab." What do you do?</summary>

Tell the AI to leave it out. That changes your words, and this lab changes markup only. "Click here" links belong on the list to fix yourself later.

</details>

<details>
<summary>The dry run ends with "Skipped: 14." What do you do?</summary>

Don't run it with --confirm yet. Open the log and see which pages were skipped, then attach the log and the script to your AI chat and ask why. If you changed those pages after your export, export again and start over with Prompt 3a in a new chat.

</details>

**Next:** [Lab 3b: Close Your Gap](day2-lab3b-close-your-gap.md)

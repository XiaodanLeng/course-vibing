# Course Vibing: Building Courses with AI, GitHub Codespaces, and the Canvas API

Materials for the **Course Vibing** track at NITIC Winter Working Connections ONLINE 2026.

Over three days you will connect a GitHub Codespace to your Canvas course, export the course so an AI assistant can audit it, and turn your ideas into Canvas pages, assignments, and fixes. Every change runs as a dry run first, and nothing goes live until you approve it. You leave with a working repository, a capstone published in your own course, and a routine you can reuse every term.

Instructor: Jonnathan Resendiz, Grand Rapids Community College

## Find It Fast

| Day | Slides | Labs | Prompts |
|---|---|---|---|
| Day 1 | [Day 1 Slides (PDF)](slides/Day1-Connect-and-Audit.pdf)<br>[Day 1 Slides (PowerPoint)](slides/Day1-Connect-and-Audit.pptx) | [Lab 1: Set Up Your Workspace](labs/day1-lab1-set-up-your-workspace.md)<br>[Lab 2: Read Your Course](labs/day1-lab2-read-your-course.md)<br>[Practice: Try a Dry Run and Save Your Work](labs/day1-practice-save-your-work.md) | [Prompt 1: Audit my course](#prompt-1)<br>[Prompt 2: Write a practice rename script](#prompt-2) |
| Day 2 | [Day 2 Slides (PDF)](slides/Day2-Build-and-Automate.pdf)<br>[Day 2 Slides (PowerPoint)](slides/Day2-Build-and-Automate.pptx) | [Lab 3a: Clean Up Your Pages](labs/day2-lab3a-clean-up-your-pages.md)<br>[Lab 3b: Close Your Gap](labs/day2-lab3b-close-your-gap.md)<br>[Automation Lab: One Change, Many Items](labs/day2-automation-lab.md) | [Prompt 3a: Review my pages](#prompt-3a)<br>[Prompt 3b: Write the script](#prompt-3b)<br>[Prompt 4: Close my gap](#prompt-4)<br>[Prompt 5: Shift dates to a new term](#prompt-5)<br>[Prompt 6: Find and replace across every page](#prompt-6)<br>[Prompt 7: Fix what my review found](#prompt-7) |
| Day 3 | [Day 3 Slides (PDF)](slides/Day3-Capstone.pdf)<br>[Day 3 Slides (PowerPoint)](slides/Day3-Capstone.pptx) | [Capstone: One Real Fix](labs/day3-capstone.md)<br>[Keeping Your Courses Current](labs/day3-keeping-courses-current.md) | [Prompt 8: Follow the same pattern](#prompt-8)<br>[Prompt 9: Verify my change](#prompt-9) |

When a slide says "Copy Prompt 3a from the guide," click Prompt 3a here, open it, and use the Copy button in the corner of the code block.

---

## Training Format

- 3 days, online through Engagez and Zoom
- About 7.5 hours of class per day (7 on Day 1, which starts after the opening kickoff), with two breaks and lunch
- Short demos followed by hands-on labs, building toward a capstone

No coding experience is required. If you already work with APIs every day, this track will likely feel basic.

The agenda below is listed by hour, counted from the start of each class block, so it reads the same in every time zone. Breaks and lunch follow the Working Connections schedule.

---

# Before Day 1

Please have these ready before the first session:

- **A Canvas access token.** Log in to Canvas, open **Account > Settings**, scroll to **Approved Integrations**, and click **New Access Token**. Some colleges require IT to approve tokens, and that can take time, so start now. If you can't create one yourself, ask your Canvas admin or online learning coordinator to create it for you. Copy it somewhere safe right away, because Canvas shows the full token only once. Without a token you can still follow along by pairing with a classmate.
- **A Canvas course where you are the instructor.** A sandbox course is best, so you can practice without students seeing anything. No sandbox? An old course with no current students works too.
- **A free GitHub account** ([github.com](https://github.com)).
- **An AI assistant.** Claude, ChatGPT, Copilot, or Gemini all work, and a free account is fine.
- **A computer with Chrome**, a reliable internet connection, a webcam, and a microphone. A second monitor helps. Everything runs in the browser, so there is nothing to install.

---

# How This Works

Every change you make this week follows the same six steps.

![Diagram of the six step Course Vibing loop: export, ask, generate, preview, publish, verify.](images/day1/2026-12-09-cv-d1-loop_en.png)

<details>
<summary>Diagram description</summary>

Six numbered cards arranged in a loop. 1, Export: save your course as a JSON file; this only reads, and nothing changes. 2, Ask: give the export to your AI assistant and ask what is missing or confusing. 3, Generate: the AI writes the content and a script that can post it to Canvas. 4, Preview, highlighted: run the script as a dry run; it prints what it would do. 5, Publish, highlighted: happy with the dry run, run it again with --confirm. 6, Verify: export again and check that only what you planned changed. A dashed arrow from Verify back to Export is labeled next change. A label under steps 4 and 5 reads: you are in control. Caption: The same six steps work for a page, an assignment, or a whole module. Nothing reaches students until you run --confirm.

</details>

Handouts you will use all week:

- [Common errors and fixes](handouts/common-errors.md)
- [Security checklist](handouts/security-checklist.md)
- [Capstone plan template](handouts/capstone-plan-template.md)

---

# Workshop Sessions

## Day 1: Connect and Audit
**Theme:** Set up your workspace and take inventory of your course

| Hour | Block |
|---|---|
| Before lunch (2.5 hours) | Welcome, your accessibility report, the big picture, and a live demo of the whole loop. A break, then Lab 1: GitHub, your Canvas token, Codespaces secrets, and the connection test |
| Lunch | |
| Hour 1 | Lab 2: export your course and run an AI audit |
| Hour 2 | Share your gaps and form groups, then ask for your first script |
| Hour 3 | Break, your first dry run, then save your work: commit and push |
| Hour 4 | An optional first real change, then open lab: catch up or try a stretch task |
| Last half hour | Exit ticket and what to bring tomorrow |

Topics covered:

- The Course Vibing loop: export, ask, generate, preview, publish, verify
- Reading your Canvas accessibility report as a real example of course problems
- Copying a template repo and storing your Canvas token safely as a Codespaces secret
- Exporting a course as JSON, and why the export can never change anything
- Using AI to audit a course for gaps, naming problems, and confusing spots
- Reading a dry run, and why nothing changes until you add --confirm
- Commit and push, so your work survives between sessions

**Slides**

[Day 1 Slides (PDF)](slides/Day1-Connect-and-Audit.pdf)

[Day 1 Slides (PowerPoint)](slides/Day1-Connect-and-Audit.pptx)

**Labs**

1. [Lab 1: Set Up Your Workspace](labs/day1-lab1-set-up-your-workspace.md)
2. [Lab 2: Read Your Course](labs/day1-lab2-read-your-course.md)
3. [Practice: Try a Dry Run and Save Your Work](labs/day1-practice-save-your-work.md)

**Prompts**

<a name="prompt-1"></a>

<details>
<summary>Prompt 1: Audit my course (Lab 2)</summary>

```
This is a Canvas course export. List anything missing, any inconsistent naming,
and anything that would confuse a student. Then suggest the one page or
assignment that would help most.
```

</details>

<a name="prompt-2"></a>

<details>
<summary>Prompt 2: Write a practice rename script (Practice)</summary>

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

---

## Day 2: Build and Automate
**Theme:** Clean up every page together, close your gap, then let a script do the repetitive work

| Hour | Block |
|---|---|
| Hour 1 | Questions from yesterday and why semantic HTML, then Lab 3a together: the review and the script |
| Hour 2 | Lab 3a together: dry run, the log, --confirm, and checking your pages, with a break in the middle. Done early? Start Lab 3b |
| Hour 3 | Lab 3b: close your gap, then show and tell |
| Lunch | |
| Hour 4 | When things break, then an automation demo |
| Hour 5 | Automation lab: dry run one automation on your sandbox |
| Hour 6 | Break, the security checklist, and your capstone plan |
| Hour 7 | Peer review and scope approval |
| Last half hour | Exit ticket |

Topics covered:

- Semantic HTML: real headings, lists, and table headers that screen readers can follow
- Asking in two steps: review the changes first, then ask for the script
- Exact before and after changes, applied only when the page still matches
- The log in run_outputs: what your script did, and what to attach when something breaks
- The "follow the same pattern" shortcut: attach a script that already works
- Turning your Day 1 gap into a fix, with new items created unpublished
- Automations that change many items at once, and checking the count in the dry run
- The security checklist and your capstone plan

**Slides**

[Day 2 Slides (PDF)](slides/Day2-Build-and-Automate.pdf)

[Day 2 Slides (PowerPoint)](slides/Day2-Build-and-Automate.pptx)

**Labs**

1. [Lab 3a: Clean Up Your Pages](labs/day2-lab3a-clean-up-your-pages.md)
2. [Lab 3b: Close Your Gap](labs/day2-lab3b-close-your-gap.md)
3. [Automation Lab: One Change, Many Items](labs/day2-automation-lab.md)

**Handouts for this afternoon:** [Security checklist](handouts/security-checklist.md) · [Capstone plan template](handouts/capstone-plan-template.md)

**Prompts**

<a name="prompt-3"></a>

<a name="prompt-3a"></a>

<details>
<summary>Prompt 3a: Review my pages (Lab 3a)</summary>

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

<a name="prompt-3b"></a>

<details>
<summary>Prompt 3b: Write the script (Lab 3a, same chat)</summary>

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

<a name="prompt-4"></a>

<details>
<summary>Prompt 4: Close my gap (Lab 3b)</summary>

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

<a name="prompt-5"></a>

<details>
<summary>Prompt 5: Shift dates to a new term (Automation lab)</summary>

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
<summary>Prompt 6: Find and replace across every page (Automation lab)</summary>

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
<summary>Prompt 7: Fix what my review found (Automation lab)</summary>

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

---

## Day 3: Capstone
**Theme:** Build, publish, and verify one real improvement to your own course

| Hour | Block |
|---|---|
| Hour 1 | Capstone rules, plans in the chat, and build sprint 1 |
| Hour 2 | Build sprint 1, a break, then a status round |
| Hour 3 | Build sprint 2: dry run and revise |
| Lunch | |
| Hour 4 | Publish, then verify against a fresh export |
| Hour 5 | Fix and finish, then showcase prep |
| Hour 6 | Break, then the showcase |
| Hour 7 | Showcase, then keeping your courses current |
| Last half hour | NITIC survey and close |

Topics covered:

- Scoping a capstone small enough to finish and verify in one day
- Building with a script that already works: "follow the same pattern"
- The status round: green, yellow, or red
- Verifying a change by comparing a before and an after export
- Sharing your work in three minutes
- A start of term routine you can reuse in any course

**Slides**

[Day 3 Slides (PDF)](slides/Day3-Capstone.pdf)

[Day 3 Slides (PowerPoint)](slides/Day3-Capstone.pptx)

**Labs**

1. [Capstone: One Real Fix](labs/day3-capstone.md)
2. [Keeping Your Courses Current](labs/day3-keeping-courses-current.md)

**Capstone document:** add your name, college, and project description to the [shared capstone document](https://docs.google.com/document/d/1Iq3vRK8nizS_SxThZ1LjGB5gJjSrZ6WmAlRXCiQvVIo/edit?usp=sharing). Your repo stays private.

**Prompts**

<a name="prompt-8"></a>

<details>
<summary>Prompt 8: Follow the same pattern (Capstone)</summary>

```
Follow the same pattern as the attached script: connect to Canvas the same way,
do a dry run by default, and only change Canvas when I add --confirm.
Create anything new unpublished. If the script changes more than one item, end
the dry run with the total number of items that would change.
```

</details>

<a name="prompt-9"></a>

<details>
<summary>Prompt 9: Verify my change (Capstone)</summary>

```
Here are two exports of my Canvas course, one from before my changes and one
from after. List exactly what changed, and tell me if anything changed that
I did not plan for.
```

</details>

---

# Resources

- **Template repo:** [github.com/grcc-resendiz/canvas-api-template](https://github.com/grcc-resendiz/canvas-api-template). The starting point for your own repo, with the connection test, the course exporter, and a troubleshooting guide.

You use two repos this week. This one, course-vibing, holds the lessons, labs, and handouts you read. In Lab 1 you copy canvas-api-template to make your own repo, and that is where your scripts and course exports live.
- **Canvas REST API documentation:** [canvas.instructure.com/doc/api](https://canvas.instructure.com/doc/api/)
- **canvasapi Python library:** [canvasapi.readthedocs.io](https://canvasapi.readthedocs.io/)

---

# License

The course materials in this repository are shared under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/). You are free to use and adapt them in your own courses. Please credit Jonnathan Resendiz, Grand Rapids Community College.

This material is based upon work supported by the U.S. National Science Foundation under Grant No. 2500623.

# Course Vibing: Building Courses with AI, GitHub Codespaces, and the Canvas API

Materials for the **Course Vibing** track at NITIC Winter Working Connections ONLINE 2026.

Over three days you will connect a GitHub Codespace to your Canvas course, export the course so an AI assistant can audit it, and turn your ideas into Canvas pages, assignments, and fixes. Every change runs as a dry run first, and nothing goes live until you approve it. You leave with a working repository, a capstone published in your own course, and a routine you can reuse every term.

Instructor: Jonnathan Resendiz, Grand Rapids Community College

## Find It Fast

| Day | Slides | Labs | Prompts |
|---|---|---|---|
| Day 1 | [Day 1 Slides (PDF)](slides/Day1-Connect-and-Audit.pdf) | [Lab 1: Set Up Your Workspace](labs/day1-lab1-set-up-your-workspace.md)<br>[Lab 2: Read Your Course](labs/day1-lab2-read-your-course.md)<br>[Practice: Try a Dry Run and Save Your Work](labs/day1-practice-save-your-work.md) | [Prompt 1: Audit my course](#prompt-1)<br>[Prompt 2: Write a practice rename script](#prompt-2) |
| Day 2 | [Day 2 Slides (PDF)](slides/Day2-Build-and-Automate.pdf) | [Lab 3a: Build Your Fix](labs/day2-lab3a-build-your-fix.md)<br>[Lab 3b: Build a Second Piece](labs/day2-lab3b-build-a-second-piece.md)<br>[Automation Lab: One Change, Many Items](labs/day2-automation-lab.md) | [Prompt 3: Build a fix for my gap](#prompt-3)<br>[Prompt 4: Build a second piece](#prompt-4)<br>[Prompt 5: Shift dates to a new term](#prompt-5)<br>[Prompt 6: Find and replace across every page](#prompt-6)<br>[Prompt 7: Fix accessibility issues](#prompt-7) |
| Day 3 | [Day 3 Slides (PDF)](slides/Day3-Capstone.pdf) | [Capstone: One Real Fix](labs/day3-capstone.md)<br>[Keeping Your Courses Current](labs/day3-keeping-courses-current.md) | [Prompt 8: Follow the same pattern](#prompt-8)<br>[Prompt 9: Verify my change](#prompt-9) |

When a slide says "Copy Prompt 3 from the guide," click Prompt 3 here, open it, and use the Copy button in the corner of the code block.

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
**Theme:** Close a gap in your course, then let a script do the repetitive work

| Hour | Block |
|---|---|
| Hour 1 | Writing the prompt: the prompt template, then a live demo from gap to fix |
| Hour 2 | Lab 3a: build your fix, with a break in the middle |
| Hour 3 | Lab 3b: build a second piece, then show and tell |
| Lunch | |
| Hour 4 | When things break, then an automation demo |
| Hour 5 | Automation lab: dry run one automation on your sandbox |
| Hour 6 | Break, the security checklist, and your capstone plan |
| Hour 7 | Peer review and scope approval |
| Last half hour | Exit ticket |

Topics covered:

- Turning your Day 1 gap into a request the AI can build from, with your course export attached
- The revise loop: as many dry runs as you need, then --confirm once
- New items created unpublished, and the before and after for anything that changes
- The "follow the same pattern" shortcut: attach a script that already works
- Reading an error and handing it back to the AI
- Automations that change many items at once, and checking the count in the dry run
- The security checklist and your capstone plan

**Slides**

[Day 2 Slides (PDF)](slides/Day2-Build-and-Automate.pdf)

**Labs**

1. [Lab 3a: Build Your Fix](labs/day2-lab3a-build-your-fix.md)
2. [Lab 3b: Build a Second Piece](labs/day2-lab3b-build-a-second-piece.md)
3. [Automation Lab: One Change, Many Items](labs/day2-automation-lab.md)

**Handouts for this afternoon:** [Security checklist](handouts/security-checklist.md) · [Capstone plan template](handouts/capstone-plan-template.md)

**Prompts**

<a name="prompt-3"></a>

<details>
<summary>Prompt 3: Build a fix for my gap (Lab 3a)</summary>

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

<a name="prompt-4"></a>

<details>
<summary>Prompt 4: Build a second piece (Lab 3b)</summary>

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

Follow the same pattern as close_gap.py: dry run by default, and only change
Canvas when I add --confirm. In the dry run, list every assignment with its
due date before and after, list anything you could not place for me to
review, then end with the total number that would change.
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

Follow the same pattern as close_gap.py: dry run by default, and only change
Canvas when I add --confirm. In the dry run, list every page that would
change and show the sentence before and after, then end with the total
number of pages that would change.
```

</details>

<a name="prompt-7"></a>

<details>
<summary>Prompt 7: Fix accessibility issues (Automation lab)</summary>

```
I attached my Canvas course export and close_gap.py, a script that already
works in my course. Here are the issues from my accessibility report:
[paste the issues].

Write a script called fix_accessibility.py that fixes these issues on the
pages listed. Do not change any wording beyond what each fix needs.

Follow the same pattern as close_gap.py: dry run by default, and only change
Canvas when I add --confirm. In the dry run, list every page and the exact
change you would make, then end with the total number of changes.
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

This material is based upon work supported by the U.S. National Science Foundation under Grant No. 2500623.

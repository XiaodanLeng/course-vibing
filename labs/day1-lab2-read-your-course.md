# Lab 2: Read Your Course

**Day 1, Hour 1 after lunch** · About 60 minutes · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps) · [Prompt 1: Audit my course](#prompt-1)

## The Inventory Nobody Has Time to Take

Ask any instructor what is wrong with their course, and most can name two or three things. Ask what is wrong with every page, every assignment, and every module at once, and the honest answer is "I don't know." Nobody has time to click through 60 pages looking for a heading that skips a level or a week that never got its quiz.

You already saw one version of this inventory this morning: your accessibility report. It found problems across the whole course that you would never catch one page at a time. This lab gives your AI assistant the same kind of whole-course view, for anything you want to ask about.

## Key Takeaways

- The **JSON export** is a complete inventory of your course in one file: modules, pages, assignments, quizzes, and settings.
- The exporter **only reads**. It can never change your course.
- AI is good at spotting patterns across a whole course: inconsistent names, missing pieces, and things that would confuse a student.
- You leave this lab with **one gap** to build on Day 2.

## How It Works

In Canvas, you see your course one page at a time, laid out for people. The JSON export lays out the same course as structured text, made for programs. JSON (JavaScript Object Notation) is just a tidy way of writing lists and labels, so a module becomes a name followed by its list of items.

That structure is what makes the AI useful. It can read every title, every due date, and every page body in one pass and compare them. A human reading the same file would need hours. The AI needs a few seconds and a clear question.

The exporter script that came with your template asks Canvas for everything in your course and writes it to a file in the `canvas_exports/` folder. Because it only asks and never changes anything, you can run it as often as you like, on any course where you are the instructor.

![Diagram comparing a course in Canvas with the same course in a JSON export, and what an AI audit can find.](../images/day1/2026-12-09-cv-d1-inventory_en.png)

<details>
<summary>Diagram description</summary>

Three cards connected by arrows. Left card, What you see in Canvas: Week 1: Introduction, with Week 1 Overview, Assignment 1, and Quiz 1; Week 2: Getting Started, with Week 2 overview and Assignment 2; then Week 3 and more. Middle card, highlighted, What the AI reads, the JSON export: a JSON excerpt with the module name Week 1: Introduction and a list of items: a Page titled Week 1 Overview, an Assignment titled Assignment 1, and a Quiz titled Quiz 1. Right card, What the AI can find: naming that doesn't match, Week 1 Overview and Week 2 overview; a week with no quiz; pages not linked in any module; missing due dates or points. Then: you pick one gap to build on Day 2. Caption: The export is the full inventory of your course. It only reads, so it can never change anything.

</details>

## Worked Example

Here is the kind of answer an audit gives, for a made up introductory course with seven weeks:

> **Missing:** Week 4 has no quiz, while every other week has one. Week 6 has no overview page.
>
> **Inconsistent naming:** Weeks 1 to 3 use "Week 1 Overview," but Weeks 5 to 7 use "Week 5 overview" in lowercase. Two assignments are named "Lab" with no number.
>
> **Could confuse a student:** The Week 2 assignment says it is due Friday, but its due date in Canvas is Sunday. Three pages are not linked in any module, so students can't find them.
>
> **One page that would help most:** A Week 6 overview that tells students what to do first, since that week has the most items.

Not every finding is right. The AI might flag a page as orphaned that you link from the syllabus on purpose. That is fine: you know your course, and you decide which findings matter.

## Steps

### Lab 2a: Export your course (15 minutes)

1. Open your Codespace. If you closed it, go to your repo, click **Code**, open the **Codespaces** tab, and click the one you made in Lab 1.
2. In the terminal, type:

   ```
   python canvas_course_json_exporter.py
   ```

3. Watch it work through modules, pages, assignments, discussions, and quizzes. It ends with a "course export complete" message.
4. In the **Explorer**, open the `canvas_exports/` folder. Right click the new `.json` file and choose **Download**.

### Lab 2b: Run the AI audit (30 minutes)

1. Open your AI assistant in a new browser tab.
2. Attach the JSON file you downloaded. Some free AI tools limit how big a file you can attach. If yours refuses the file or seems to skip parts of your course, try a smaller course.
3. Paste this prompt:

<a name="prompt-1"></a>

<details>
<summary>Prompt 1: Audit my course</summary>

```
This is a Canvas course export. List anything missing, any inconsistent naming,
and anything that would confuse a student. Then suggest the one page or
assignment that would help most.
```

</details>

4. Read the answer and check two or three findings against your course in Canvas. Are they real?
5. Pick **one gap** to build tomorrow. One of your accessibility issues counts. Write it down in a sentence, such as "Week 6 needs an overview page."

### Lab 2c: Share your gap (Hour 2)

Post your gap in the chat with one sentence on why it matters to your students. Listen for gaps like yours: those are good people to team up with.

## On the Job

Run an export at the start of every term and ask the same audit question. It takes five minutes and catches the leftovers from last term: old dates, broken names, and pages that drifted out of their modules. Save each export with its date, and you also have a record of how the course changed over time.

## Common Misconceptions

- **"Exporting my course could change something."** The exporter only reads. Your course is exactly the same after you run it.
- **"The AI audit is always right."** It is a strong first pass, not a final answer. Check a few findings before you act on them.
- **"The export has my students' data in it."** The exporter collects course content: modules, pages, assignments, quizzes, and file names. It does not collect grades or student submissions. Even so, look over what you upload, and follow your college's rules about which AI tools you can use.
- **"I need a perfect course before I start."** The opposite. The messier the course, the more useful the audit.

## Try It

<details>
<summary>An audit says "Week 3 Reading" and "week 4 reading" are inconsistent. Is that worth fixing?</summary>

Usually yes. Small naming differences make a course look unfinished and make it harder for students to scan modules. It is also exactly the kind of change a script can fix across the whole course in one run, which you will try on Day 2.

</details>

<details>
<summary>Why is it safe to run the exporter on a live course with students in it?</summary>

Because it only reads. It asks Canvas for information and writes it to a file in your Codespace. It never sends a change back to Canvas.

</details>

**Next:** [Practice: Try a Dry Run and Save Your Work](day1-practice-save-your-work.md)

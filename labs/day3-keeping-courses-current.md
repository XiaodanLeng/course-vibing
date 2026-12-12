# Keeping Your Courses Current

**Day 3, Hour 7** · About 30 minutes · [Back to the course home](../README.md)

**Jump to:** [The start of term routine](#the-start-of-term-routine) · [Where to find everything](#where-to-find-everything)

## After This Week

The scripts you built this week don't expire when the course ends. Your repo now holds a small library of fixes you trust, and the routine you practiced works on any course where you are the instructor. This page is the short version to come back to at the start of every term.

## Key Takeaways

- The **start of term routine** is five steps: export, audit, shift dates, check accessibility, verify.
- **Reuse your scripts.** Attach one that works and say "follow the same pattern."
- **Sandbox first**, dry run every time, and run the security checklist before every `--confirm`.

## The Start of Term Routine

1. **Export.** Open your Codespace and run `python canvas_course_json_exporter.py`. Save the export with its date.
2. **Audit.** Give the export to your AI with [Prompt 1: Audit my course](day1-lab2-read-your-course.md#prompt-1). Fix what matters most first.
3. **Shift dates.** Attach the new term's academic calendar and your `shift_dates.py`, and ask for the same shift with "follow the same pattern." Read the dry run, check the count, and review anything it flags.
4. **Check accessibility.** Run your accessibility report. Fix what it finds with `fix_accessibility.py`, or ask for a new script that follows the same pattern.
5. **Verify.** Export again and ask your AI to compare the before and after exports, using [Prompt 9: Verify my change](day3-capstone.md#prompt-9).

To work on a different course, change your `COURSE_ID` secret and restart your Codespace.

## Keeping Your Setup Working

- **Your token expires.** When a script says "Invalid access token," make a new token in Canvas, update your `CANVAS_TOKEN` secret, and restart your Codespace.
- **Your Codespace is a workspace, not storage.** Commit and sync before you close it. If GitHub deletes an unused Codespace, open a new one from your repo and your scripts are all there.
- **Name your scripts for what they do**, such as `shift_dates.py` or `add_overviews.py`, so next term you know which one to attach.
- **Your repo stays private.** Your course exports and scripts are yours.

## Where to Find Everything

- **This course guide:** [github.com/grcc-resendiz/course-vibing](https://github.com/grcc-resendiz/course-vibing). Every lab, prompt, and handout from the week.
- **Your own repo:** your scripts from this week, on GitHub under your account.
- **The template:** [github.com/grcc-resendiz/canvas-api-template](https://github.com/grcc-resendiz/canvas-api-template), for setting up a fresh repo or sharing with a colleague.
- **Handouts:** [Common errors and fixes](../handouts/common-errors.md) · [Security checklist](../handouts/security-checklist.md)

## Try It

<details>
<summary>It's the first week of a new term, and you want to move last term's course forward. Which scripts do you run, and in what order?</summary>

Export first, so you have a before picture. Then ask for a new `shift_dates.py` with the new calendar attached, dry run it, check the count and anything flagged, and run it once with --confirm. Run your accessibility report and fix what it finds. Then export again and verify. Sandbox copy first if you have one.

</details>

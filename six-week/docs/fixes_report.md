# Fixes report: *Course Vibing* materials → our Week 1 (17 Dec 2026)

Sources checked: GitHub repository (labs, handouts, 5 PNG diagrams), the Canvas cartridge `jonnathan-resendiz-sandbox-export.imscc` (64 pages, 9 assignments, 2 quizzes), and the three `.pptx` decks (118 slides). Standard: WCAG 2.1 AA. Tool: `scripts/check_accessibility.py` plus manual review. The source materials themselves were not edited (GitHub is read-only for us). **Fixed** means fixed in our adapted copies; **To do** means it's still in the source and must be fixed when that piece is adapted.

## 1. Licence
| Item | Status |
|---|---|
| README now states CC BY 4.0 | Fixed (by the author) |
| Credit line on every adapted page: author, GRCC, NSF Grant 2500623, link to CC BY 4.0, "changes were made" | Fixed (all 8 Week 1 pages) |
| No LICENSE file in the repository root, so GitHub does not detect the licence | To do (suggest to the author) |

## 2. Repository (Markdown labs and handouts → Canvas pages)
| Issue | Criterion | Before | After |
|---|---|---:|---:|
| Heading 1 inside the page (clashes with the Canvas page title) | 1.3.1 | 1 per lab | 0 |
| Relative image paths (`../images/...`) that break in Canvas | functional | 1 per diagram | 0: images uploaded to Course Files by the create script |
| Relative links to `.md` files and `../README.md` | functional | 2–3 per lab | 0: replaced by Canvas page links |
| Data tables without caption or `scope` | 1.3.1 (advisory) | n/a (Markdown) | All tables have a caption and `scope` |
| Callout labels as bold text | 1.3.1 | — | Real Heading 3 |
| "Day 1/Day 2" timing, Engagez, Eastern-time breaks | content | — | Rewritten for six Thursday sessions |
| Alt text and text descriptions of diagrams | 1.1.1 | Already good | Kept; inventory description notes Week 3 |
**Result:** 8 Week 1 pages have 0 WCAG markup issues (`pages/week1/`).

## 3. Course cartridge (.imscc)
Overall: well built. There are no missing alt texts, no Heading 1 inside pages, no skipped heading levels, and no "click here" links.

| Issue | Criterion | Count | Where | Fix when adapted |
|---|---|---:|---|---|
| Images hosted on his college's Canvas (`grcc.instructure.com/courses/952/files/...`); the files are not in the cartridge | functional | 4 | Home page buttons | Recreate the buttons or replace them with text links; upload any images to our shell |
| Bold paragraph used as a heading | 1.3.1 | 6 | "Open the shared … document" (4), "Slide 1/2 —" (2) | Make them Heading 3 |
| Process shown as one bold line with arrows ("Canvas → Codespaces → …") | 1.3.1 | 4 | Workflow, Day 2, Day 3, From Canvas to JSON | Use an ordered list (screen readers read each "→" as "right arrow") |
| Table header cells without `scope` | advisory (H63) | 7 tables | Day 3–5 overviews, calendar, judgment, classify, approve | Add `scope="col"` |
| Links to his cohort's Google Docs | content | 4 | Day 4–5 pages | Replace with our shared doc |
| Tool-specific wording ("ChatGPT") | content | 31 pages | Throughout | Make it tool-neutral (Claude, ChatGPT, Copilot, Gemini) |
| Alt text starting with "Button:" | 1.1.1 (minor) | 3 | Home page | Use the destination only, e.g. "Announcements" |
| Unpublished items (Start Here module, one page, Module 1 quiz) | content | 3 | — | Decide whether to keep them |
Detail: `workshop/before_after/cartridge_markup_check.txt`.

## 4. Slides (.pptx)
| Issue | Criterion | Count | Fix |
|---|---|---:|---|
| Slides with no title (full-slide diagrams) | 2.4.2 / PowerPoint checker "Missing slide title" | 8 (Day 1: slides 7–10, 18, 27, 41; Day 2: slide 18) | Add a title placeholder (it can sit off-slide) |
| Pictures with no alt text and not marked decorative | 1.1.1 | 9 (title, welcome and closing slides in each deck) | Mark them decorative, or add alt text |
| Diagram alt text shorter than the text inside the image | 1.1.1 | 3 (kitchen, pipeline, AI-to-Canvas) | Put the full text in the speaker notes or on a page |
| Grey "next change" label in the loop diagram, 2.37:1 | 1.4.3 | 1 | Darken to ≥ 4.5:1 |
| Inventory diagram says "Day 2" | content | 1 | Change to "Week 3" |
| AI-to-Canvas diagram uses ChatGPT logos and a seven-step model that differs from the six-step loop | content (consistency) | 1 | Don't reuse; use the six-step loop |
| Slide notes are present on every slide (good) | — | 118/118 | — |

Diagrams found only in the slides were extracted to `pages/from_slides/` (kitchen, pipeline, AI-to-Canvas). The kitchen analogy fits Week 1 and is a candidate to add.

## 5. Fixed on the branch `six-week-adaptation` (XiaodanLeng/course-vibing)
| File | Fix |
|---|---|
| `slides/Day1-Connect-and-Audit.pptx` | Titles added to slides 7–10, 18, 27, 41 (placed above the slide, so the design is unchanged); 3 icons marked decorative; full diagram text added to the notes of slides 7–9; loop diagram on slide 10 uses the darker label |
| `slides/Day2-Build-and-Automate.pptx` | Title added to slide 18; 3 icons marked decorative |
| `slides/Day3-Capstone.pptx` | 3 icons marked decorative |
| `images/day1/...loop_en.png` | "next change" label darkened from 2.37:1 to 7.05:1 |
| `six-week/` | Week 1 pages, scripts, reports, and the diagrams extracted from the slides |
After these fixes, every slide in all three decks has a title, and every picture has alt text or is marked decorative.
Not changed: his "Day 2" inventory diagram, which is correct for his three-day course. Our Week 1 copy says "Week 3". The PDFs were not regenerated, because the deck font (Nunito Sans) isn't available here. To bring them up to date, re-export them from the fixed .pptx files (File → Export → PDF, with "tagged" on).

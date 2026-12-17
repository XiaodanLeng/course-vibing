# Before/after accessibility check: "Lab 2: Read Your Course"

**Before:** Resendiz, *Course Vibing*, `labs/day1-lab2-read-your-course.md`, converted to HTML as it would land if pasted into a Canvas page (`before_his_lab2.html`).
**After:** our Week 1 page *Week 1 Lab 2: Read Your Course and Its Accessibility Report* (`after_our_lab2.html`, built from `pages/week1/05_lab2.html`).
**Standard:** WCAG 2.1 AA. **Tool:** `scripts/check_accessibility.py` (read-only, standard library), plus a manual review.

## Automated check

| Criterion | Issue | Before | After |
|---|---|---:|---:|
| 1.3.1 Info and Relationships | Heading 1 inside the page (Canvas already uses h1 for the title) | 1 | 0 |
| — (functional) | Image path Canvas cannot resolve (`../images/...`) | 1 | 0 |
| — (functional) | Links Canvas cannot resolve (`../README.md`, `*.md`) | 2 | 0 |
| | **Total, WCAG 2.1 AA** | **1** | **0** |
| | **Total, broken in Canvas** | **3** | **0** |

To show that the checker can find problems, it was also run on a test page with eight planted errors (a skipped heading level, a bold "heading", a typed list, a missing alt, a file-name alt, "click here", a table with no headers, and 2.85:1 contrast). It found all eight.

## Manual review

| Check | Before | After |
|---|---|---|
| 1.1.1 Alt text and long description for the diagram | Pass: short alt plus a full text description in a disclosure | Pass, kept. Description notes Week 3 instead of "Day 2" |
| 1.4.3 Contrast of text inside the diagram (sampled pixels) | Inventory diagram: blue labels 4.8:1, grey "Week 3 …" 4.8:1, body text higher. Pass | Same image. (Elsewhere, the grey "next change" label in the loop diagram is 2.37:1. Fix it when the .pptx sources arrive.) |
| 2.4.4 Link purpose | Pass ("Back to the course home", named labs) | Pass, with links to Canvas pages |
| 1.3.1 Table semantics | No data tables | Tables have captions, `scope="col"` and `scope="row"` |
| Content fit | References "Day 2", Engagez, the Zoom chat; no WCAG/Title II framing; no accessibility audit in the AI prompt | Adds the accessibility count as a baseline and a WCAG 2.1 AA audit section to Prompt 1 |

## Reading
His page was already carefully built: good alt text, a text description of the diagram, no skipped headings, and descriptive links. The WCAG failure comes from **moving Markdown into Canvas**, not from his writing. That is a useful teaching point for Week 2: content can be accessible on GitHub and still fail when it is pasted into Canvas.

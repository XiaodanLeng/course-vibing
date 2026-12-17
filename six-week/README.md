# Six-week adaptation: Build & Check Your Canvas Course with AI

This folder adapts *Course Vibing* by Jonnathan Resendiz, Grand Rapids Community College (NITIC Winter Working Connections 2026), for a six-week faculty workshop at Pasadena City College. The original is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This material is based upon work supported by the U.S. National Science Foundation under Grant No. 2500623. Changes: rewritten as Canvas pages for a six-week format, with an accessibility audit (WCAG 2.1 AA) added.

| Path | What it is |
|---|---|
| `pages/week1/NN_name.html` | Week 1 Canvas pages. The page title is the HTML comment on line 1 |
| `pages/week1/images/` | Diagrams used by the pages (the inventory diagram says "Week 3") |
| `scripts/create_week1_pages.py` | Creates the pages and the Week 1 module. Dry run by default; `--confirm` to apply. Everything is created unpublished, and existing titles are never duplicated. Logs to `run_outputs/` |
| `scripts/canvas_course_json_exporter.py` | Read-only course export (from canvas-api-template), with announcements added and `--modules` for a smaller export. It prints what it does and doesn't export about students |
| `scripts/check_accessibility.py` | Read-only WCAG 2.1 AA markup check for page HTML |
| `docs/course-vibing-mapping.md` | Original materials mapped to the six weeks: reuse, adapt, missing |
| `docs/fixes_report.md` | Accessibility and path fixes in the repository, the course cartridge and the slides |
| `docs/before_after/` | Before/after check of Lab 2 |
| `images/from_slides/` | The kitchen diagram, which appears only in the Day 1 slides |

Run from the folder that holds `scripts/` and `pages/`:

```
python scripts/canvas_course_json_exporter.py               # whole course
python scripts/canvas_course_json_exporter.py --modules 1,2   # first two modules only
python scripts/check_accessibility.py pages/week1/*.html
python scripts/create_week1_pages.py            # dry run
python scripts/create_week1_pages.py --confirm  # apply
```

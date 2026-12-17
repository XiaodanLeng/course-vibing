# Mapping: *Course Vibing* (Resendiz, GRCC) → *Build & Check Your Canvas Course with AI* (6 weeks)

Source: github.com/XiaodanLeng/course-vibing (copy of grcc-resendiz/course-vibing), read 2026-12-17.
Key: **Reuse** = adopt with light edits · **Adapt** = keep the idea, change scope/context · **Missing** = we must write it.

## Licence and credit
- Updated 2026-12-17: the README now places the materials under **CC BY 4.0** (credit Jonnathan Resendiz, Grand Rapids Community College). A LICENSE file in the repository root would let GitHub detect it; worth suggesting to him.
- CC BY requires attribution, a link to the licence, and a note that changes were made. Every adapted page carries: "Adapted from *Course Vibing* by Jonnathan Resendiz, Grand Rapids Community College … NSF Grant No. 2500623. Shared under CC BY 4.0. Changes: rewritten for Canvas and for a six-week format."

## Mapping table

| His item | Our week | Status | What changes |
|---|---|---|---|
| "Before Day 1" checklist (token, sandbox, GitHub, AI, Chrome) | 1 (pre-work) | Adapt | PCC faculty create tokens without approval; sandboxes requested by facilitator; sandbox naming convention |
| Six-step loop + diagram (export → ask → generate → preview → publish → verify) | 1 | Reuse | Becomes the spine of all six weeks |
| Day 1 slides: "Your accessibility report", "205 to 0" demo | 1 | Adapt | Frame with WCAG 2.1 AA and the DOJ Title II deadline (24 Apr 2027); use the user's own MATH 010 numbers |
| Lab 1: repo from template, Codespaces secrets, connection test + setup diagram | 1 | Reuse | Keep Codespaces secrets (token never in a file); add our folder layout (scripts/, pages/, exports/, run_outputs/) |
| Lab 2: JSON export + Prompt 1 audit + inventory diagram | 1 | Adapt | Add read-only accessibility audit; gap is built in Week 3, not "Day 2" (diagram text needs editing) |
| Practice: Prompt 2 rename dry run, commit/push + save diagram | 1 | Reuse | Week 1 stops at the dry run (read-only week); --confirm moves to Week 2 |
| Common errors handout | 1–6 | Reuse | Add PCC-specific rows (folder layout errors, `.env` vs secrets) |
| Security checklist | 1–6 | Reuse | Add "no student data in the export you upload" per PCC AI policy |
| Lab 3a: semantic HTML (Prompts 3a/3b, exact before/after, log) | 2 | Reuse | User's semantic_html.py (89 fixes, MATH 010) is the showcase |
| Prompt 7: alt text and "click here" links | 2 | Adapt | Moved from his automation lab into Week 2 |
| Lab 3b: close your gap (Prompt 4, create unpublished, no duplicates) + revise diagram | 3 | Adapt | Widen from "one gap" to new pages, assignments and quizzes |
| Accessible page templates (cards, tables with headers, colour contrast) | 3 | Missing | Use Start Here page as the model |
| Math/STEM content (equation editor/MathML, alt text for graphs) | 3 | Missing | Not in his materials |
| Creating assignments and quizzes by API (Classic vs New Quizzes limits) | 3 | Missing | Not in his materials |
| Video captions, PDF/Office documents | 3 | Missing | Not in his materials |
| Prompt 6: find and replace on every page | 4 | Reuse | — |
| Automation lab: "check the count in the dry run" | 4 | Reuse | — |
| Prompt 5: shift dates with the academic calendar | 5 | Adapt | Add term-length compression (16 → 6 weeks), week-offset method, lost holidays |
| Dates written in page text (e.g. "due Friday, Sept 12") | 5 | Missing | Align text with Canvas due dates |
| Prompt 9: compare two exports | 5, 6 | Adapt | Also compare two course versions (summer vs fall) |
| Keeping your courses current (start-of-term routine) | 5 | Reuse | — |
| Capstone, plan template, 3-minute showcase, status round | 6 | Reuse | Before/after accessibility counts as the showcase metric |
| Timing: 3 days × ~7.5 h (~22 h) | all | Adapt | We have 12 contact hours; labs split into in-session + between-session homework |
| ChatGPT / plain-chat prompt variants | all | Adapt | He says "any AI works"; we already have 3 prompt versions |
| Zoom recording, attendance log for stipend hours | all | Missing | — |
| Slides (.pptx and PDF; 46 + 40 + 32 slides) | 1–6 | Adapt | Three Day 1 diagrams are only in the slides (kitchen, pipeline, AI-to-Canvas); kitchen reusable in Week 1 |
| Cartridge: Start Here module, readiness check assignment | 1 (pre-work) | Adapt | Readiness check → our "Before the Session" checklist as a graded 0-point assignment |
| Cartridge: daily exit tickets (assignments), Module 1 quiz (Classic) | 1–6 | Adapt | Weekly exit ticket; worked example for Week 3 (assignments and quizzes) |
| Cartridge Day 3: import old course into new shell, import verification checklist | 5 | Reuse | Matches our calendar plan (copy summer course into winter shell) |
| Cartridge Day 3: semester calendar, instructional-week date map, approve/revise/exclude changes, ambiguous date references | 5 | Reuse | Fills most of the Week 5 gap, including dates written in page text |
| Cartridge Day 5: safe public repository and mini-presentation | 6 | Adapt | Showcase format |

## Coverage by week
| Week | Reuse | Adapt | Missing |
|---|---|---|---|
| 1 Setup + read-only check | 5 | 3 | 0 |
| 2 Fix pages safely | 1 | 1 | 0 |
| 3 Build new accessible items | 0 | 1 | 4 |
| 4 Changes at scale | 2 | 0 | 0 |
| 5 Calendar, text dates, versions | 3 | 2 | 0 |
| 6 Own course + showcase | 1 | 1 | 0 |

Week 3 is the main writing gap (accessible templates, math/STEM, captions, documents); the cartridge's Day 3 now covers Week 5, including dates in page text.

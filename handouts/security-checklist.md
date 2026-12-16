# Security Checklist

[Back to the course home](../README.md)

Run through this list **before every --confirm**. It takes a minute.

- [ ] My token lives only in Codespaces secrets. It is not in the code, in my chat with the AI, or in a screenshot.
- [ ] I read the dry run output line by line, and the log in `run_outputs/` for the details.
- [ ] The course ID is my sandbox, or the course I actually mean to change.
- [ ] I know what this script changes, and whether it deletes anything.
- [ ] No student names, grades, or IDs went into a public AI tool.
- [ ] New items are created unpublished, so I can review them in Canvas first.
- [ ] I committed and pushed my script before running it for real.

**If your token is ever exposed:** delete it in Canvas under **Account > Settings > Approved Integrations**, make a new one, and update your `CANVAS_TOKEN` secret.

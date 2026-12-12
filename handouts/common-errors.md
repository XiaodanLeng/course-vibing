# Common Errors and Fixes

[Back to the course home](../README.md)

Most errors this week come from setup, not from you. Find what you see in the first column. For anything not on this list, copy the **full** error message and give it to your AI assistant with the script.

| What you see | What it usually means | The fix |
|---|---|---|
| "Missing required environment variables" | The script can't find your secrets | Check that all three secrets exist in your repo under **Settings > Secrets and variables > Codespaces**. If you added them after opening the Codespace, stop and restart it. |
| "Invalid access token" or "Unauthorized" | The token is wrong, expired, or has an extra space | Make a new token in Canvas, update the `CANVAS_TOKEN` secret, and restart the Codespace. |
| "Not Found" | Wrong course ID or Canvas address | Check the number after `/courses/` in your course address. Use your Canvas address with nothing after the domain. |
| "COURSE_ID must be a number" | The course ID has letters or spaces in it | Use only the digits, such as `123456`. |
| "Forbidden" or "Unauthorized" on one action | You are not an instructor in that course | Use a course where you have instructor access, such as your sandbox. |
| "No module named ..." | A library is missing | If your Codespace just opened, wait until the terminal finishes installing. Otherwise run `pip install -r requirements.txt`, or `pip install` with the missing name, then run the script again. |
| `NameError` or `SyntaxError` | A typo in the code, or extra text from the AI's answer pasted in with it | Make sure the file has only the code from the code block. If it still fails, paste the full error back to the AI and ask for a corrected script. |
| An error about a date when creating an assignment | The date format Canvas expects | Ask the AI to use a full date and time with your time zone, such as `2026-12-17T23:59:00-05:00`. |
| The script runs, but the page looks wrong in Canvas | The page formatting (HTML) is off | Describe what looks wrong to the AI, then dry run again before you confirm. |
| The same page shows up twice | The script ran twice with --confirm | Delete the extra page in Canvas, and ask the AI to update a page by its title instead of always creating a new one. |

The template repo also has a longer [troubleshooting guide](https://github.com/grcc-resendiz/canvas-api-template/blob/main/TROUBLESHOOTING.md).

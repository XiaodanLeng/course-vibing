# Lab 1: Set Up Your Workspace

**Day 1, before lunch** · About 75 minutes · [Back to the course home](../README.md)

**Jump to:** [Steps](#steps)

## A Familiar Afternoon

Picture an instructor the week before a new term. The course needs new due dates on 40 assignments, a corrected link on 12 pages, and a missing heading fixed on every weekly overview. Each change takes a minute or two in the Canvas editor. Multiply that across every page, and the afternoon is gone, along with any time to think about teaching.

Now picture the same instructor typing one request to an AI assistant, reading a short preview of what will change, and approving it. The work that took an afternoon takes a few minutes, and the instructor still checks every change before students see it.

That second picture is what this week is about. First you need a workspace. This lab sets it up, and you only do it once.

## Key Takeaways

- Your **GitHub repository (repo)** keeps your scripts safe between sessions.
- Your **Codespace** is a full workspace that runs in your browser, so there is nothing to install.
- Your **Canvas access token** lets scripts act for you in Canvas. It lives in **Codespaces secrets**, never in your code and never in a chat with an AI.
- The **connection test** proves everything works before you change anything.

## How It Works

Canvas has two front doors. The one you know is the website, where you click through menus to change a page. The other is the **Canvas API** (application programming interface), a door built for programs instead of people. A short Python script can walk through that door and do in seconds what takes many clicks on the website.

To use that door, a script needs three things: the address of your Canvas site, a key that proves the script is acting for you, and the number of the course to work on. Those are your three secrets: `CANVAS_URL`, `CANVAS_TOKEN`, and `COURSE_ID`.

The template repo you copy today already has a working connection script and a course exporter. You will not write either one. Your job is to give them the three secrets and open your Codespace.

Codespaces secrets matter because your token is powerful. Anyone holding it can do anything in Canvas that you can do. Storing it as a secret means GitHub encrypts it and hands it to your Codespace only while it runs. It never appears in your files, so you can share your repo without sharing your key.

![Diagram of the four Lab 1 steps: copy the template, add three secrets, open a Codespace, and test the connection.](../images/day1/2026-12-09-cv-d1-setup_en.png)

<details>
<summary>Diagram description</summary>

Four numbered cards connected by arrows. 1, Copy the template: on GitHub, click Use this template to make your own repo, from canvas-api-template. 2, highlighted, Add three secrets: in your repo settings, under Codespaces secrets, add CANVAS_URL, CANVAS_TOKEN, and COURSE_ID. 3, Open a Codespace: Code, then Codespaces, then Create codespace on main; it builds in a few minutes. 4, Test the connection: in the terminal, run python canvas_template.py; you should see your course name and modules. A green note below: added a secret after the Codespace was already open? Stop and restart the Codespace, or create a new one; a running Codespace does not see new secrets. Caption: You do this setup once. After that, every session starts by opening your Codespace.

</details>

## Worked Example

Here is what the three secrets look like for a made up college. Yours will have different values.

| Secret | Example value | Where to find yours |
|---|---|---|
| `CANVAS_URL` | `https://sampletech.instructure.com` | The address of your Canvas site, with nothing after the domain |
| `CANVAS_TOKEN` | A long string of letters and numbers | Canvas, **Account > Settings > Approved Integrations > New Access Token** |
| `COURSE_ID` | `123456` | The number after `/courses/` in your course address |

For example, if your course opens at `https://sampletech.instructure.com/courses/123456/modules`, your course ID is `123456`.

## Steps

### Lab 1a: Make your own repo (15 minutes)

1. Sign in to [github.com](https://github.com). If you don't have an account yet, create a free one now.
2. Open the template: [github.com/grcc-resendiz/canvas-api-template](https://github.com/grcc-resendiz/canvas-api-template).
3. Click the green **Use this template** button, then **Create a new repository**.
4. Give it a name, such as `my-course-vibing`, choose **Private**, and click **Create repository**. Private means only you can see your scripts and course exports.

You now have your own copy. Changes you make here never touch the original template.

### Lab 1b: Add your token and secrets (15 minutes)

1. In Canvas, open **Account > Settings**, scroll to **Approved Integrations**, and click **New Access Token**. Give it a purpose such as "Course Vibing" and an expiration date a few months out.
2. Copy the token right away. Canvas shows it only once. If you can't create a token yourself, ask your Canvas admin or online learning coordinator to create one for you, and save it somewhere safe.
3. In your new repo on GitHub, click **Settings** (the tab across the top of the repo, not your profile settings).
4. In the left menu, open **Secrets and variables**, then **Codespaces**.
5. Click **New repository secret** three times to add:
   - `CANVAS_URL`: your Canvas address, with no slash at the end
   - `CANVAS_TOKEN`: the token you just copied
   - `COURSE_ID`: the number of your sandbox course (or an old course with no current students)

**No token yet?** Pair up with a classmate who has one and follow along on their screen. You can add your own secrets later and everything will still work.

### Lab 1c: Open your Codespace (15 minutes)

1. Go back to the main page of your repo (the **Code** tab).
2. Click the green **Code** button, open the **Codespaces** tab, and click **Create codespace on main**.
3. Wait a few minutes while it builds. You will see an editor that looks like Visual Studio Code, right in your browser. The terminal at the bottom keeps installing for a minute or two after the editor appears. Wait until it stops before you run anything.
4. Take a short tour:
   - **Explorer** (left side): your files, including `canvas_template.py` and `canvas_course_json_exporter.py`
   - **Terminal** (bottom): where you type commands to run scripts
   - **Source Control** (left side): where you save your work back to GitHub, covered later today

### Lab 1d: Test the connection (15 minutes)

1. Click in the terminal and type:

   ```
   python canvas_template.py
   ```

2. Press Enter. A working connection prints your course name, the course ID, and a list of your modules, ending with a success message.
3. Got an error instead? Open [Common errors and fixes](../handouts/common-errors.md). Most first-day errors are a token, a course ID, or a secret added after the Codespace opened.

## On the Job

Once this works, your morning routine for any course change is short: open your repo, open your Codespace, and start working. The setup you did today does not need to be repeated for each course. To work on a different course, you only change the `COURSE_ID` secret and restart the Codespace.

## Common Misconceptions

- **"I need to know Python to do this."** You don't. Today you run scripts that already exist. Later, the AI writes the scripts, and you learn to read the few lines that matter.
- **"My token is safe to paste into a chat if I delete it after."** It isn't. Treat the token like a password. If it ever ends up in a chat, a file, or a screenshot, delete it in Canvas and make a new one.
- **"The Codespace is where my work is saved."** The Codespace is a workspace, not storage. Your work is safe once it is pushed to your repo, which you practice later today.
- **"Running a script might break my course."** The connection test only reads. Nothing in Day 1 changes your course unless you add --confirm on purpose.

## Try It

<details>
<summary>Your course opens at https://sampletech.instructure.com/courses/98765/pages. What is the COURSE_ID, and what is the CANVAS_URL?</summary>

The course ID is `98765`, the number after `/courses/`. The Canvas URL is `https://sampletech.instructure.com`, with nothing after the domain.

</details>

<details>
<summary>You added CANVAS_TOKEN while your Codespace was open, and the script still says the secret is missing. Why?</summary>

A running Codespace only sees the secrets that existed when it started. Stop and restart the Codespace, or create a new one, and run the script again.

</details>

**Next:** [Lab 2: Read Your Course](day1-lab2-read-your-course.md)

# Class 10 Objective Question Practice & Adaptive CLI Exam Engine (`README.md`)

> **Developed by `<YashDevelopers/>`**  
> A command-line test-prep and objective-question practice tool built with **Python** and **MongoDB** for **Class 10 Science, Math, and SST**. It uses a focused **4-hour sprint** style and **no save-state** during a session so students stay focused until they finish.

---

## Table of Contents

1. [Project Overview & Main Goal](#1-project-overview--main-goal)
2. [Why Objective Question Practice Matters for Class 10](#2-why-objective-question-practice-matters-for-class-10)
3. [Main Features](#3-main-features)
4. [How the Program Flows](#4-how-the-program-flows)
5. [Project Files & Data Format](#5-project-files--data-format)
6. [How to Use the Tool Step by Step](#6-how-to-use-the-tool-step-by-step)
7. [15-Question Starting Test & Level Rules](#7-15-question-starting-test--level-rules)
8. [How Difficulty Paths Work (Weak, Medium, Strong)](#8-how-difficulty-paths-work-weak-medium-strong)
9. [How Answer Checking Works (`difflib.SequenceMatcher`)](#9-how-answer-checking-works-difflibsequencematcher)
10. [How Scores Are Saved in MongoDB and `db.txt`](#10-how-scores-are-saved-in-mongodb-and-dbtxt)
11. [The 4-Hour Sprint & "No Memory" Rule](#11-the-4-hour-sprint--no-memory-rule)
12. [Setup & Installation Guide](#12-setup--installation-guide)
13. [How to Upload to GitHub](#13-how-to-upload-to-github)
14. [How to Practice Science, Math, and SST Effectively](#14-how-to-practice-science-math-and-sst-effectively)
15. [Common Issues & Code Notes to Watch](#15-common-issues--code-notes-to-watch)
16. [Future Plan: Teacher-Upload Website](#16-future-plan-teacher-upload-website)

---

## 1. Project Overview & Main Goal

This project is a **command-line practice tool for objective questions** written in **Python** and connected to **MongoDB**. It is made for **Class 10 students** studying three subjects:

* **Science** (basic facts, terms, laws, and short answers from Physics, Chemistry, and Biology)
* **Math** (formulas, rules, properties, and quick objective answers)
* **SST** (important dates, places, terms, and facts from History, Geography, Civics, and Economics)

Instead of making every student answer the exact same questions in one straight line, the program starts with a **15-question check**. Based on that score, it labels the student as **`weak`**, **`medium`**, or **`strong`**, and sends them to **Easy**, **Medium**, or **Hard** question sets stored in `question.json`.

Scores and percentages are saved in **MongoDB** (and written to `db.txt` during the starting test), while live progress inside a round is not saved mid-way so the student stays locked in and finishes the work.

This tool helps solve three common study problems:

1. **Reading notes without testing memory:** Reading a chapter feels easy, but typing the answer in the terminal shows what you actually remember.
2. **Same questions for every skill level:** A student who already knows the basics should not spend time on easy questions, while a student who needs basics should build up step by step.
3. **Slow or costly answer grading:** Instead of calling paid AI tools for every answer, the code uses Python's built-in `difflib.SequenceMatcher` with a `0.75` score limit. It runs right on your computer for free and gives instant results.

---

## 2. Why Objective Question Practice Matters for Class 10

Class 10 exams test both **what you know** and **how fast and cleanly you recall it**. Objective questions—such as one-word answers, short terms, formula outputs, and direct facts—are a big part of school tests and practice papers.

Students often lose easy marks on objective questions because of simple habits:

* **Small spelling slips or extra spaces:** Typing `"Photosynthesis "` instead of `"photosynthesis"` or missing one letter can break a strict exact-match check.
* **Picking the wrong difficulty:** Easy-only practice feels comfortable but does not prepare you for harder questions. Jumping straight into hard questions too early can feel overwhelming.
* **Waiting too long to check answers:** Checking answers hours later is weaker than seeing right away if you got it right or wrong.
* **Getting pulled away by distractions:** Switching apps or stopping halfway breaks study momentum.

Practicing in a clean terminal window with instant feedback and clear levels turns objective questions into a steady daily drill.

---

## 3. Main Features

* **Continuous Terminal Menu (`while True`):** Shows the `< YashDevelopers/>` banner and Class 10 SST, Math, and Science exam message, then asks for the student's name.
* **15-Question Starting Test (`getting_score` and `get_strength`):** Tests starting skill out of 15 and sets the level to `weak`, `medium`, or `strong`.
* **Student Lookup in MongoDB:** Cleans the name with `.strip().lower()` and checks `collection.find_one({'name': name})` to see if the student already took the starting test.
* **Three Difficulty Sets (`easy_set_q`, `med_set_q`, `hard_set_q`):** Reads questions from `question.json` using group keys (`arr1` to `arr7` for Easy, `arr8` to `arr14` for Medium, and `arr15` to `arr20` for Hard).
* **Smart Paths & Retries:**
  * `strong` students go straight to Hard questions, with one retry if their score is below `33%`.
  * `medium` students pick whether to skip Easy (`1`) or skip Medium (`2`), with retry and next-step options.
  * `weak` students go through Easy, Medium, and Hard sets, with retry chances when scores are below `33%`.
* **Flexible Answer Matching (`get_similarity`):** Uses `difflib.SequenceMatcher(None, user_ans, computer_ans).ratio() >= 0.75` after cleaning text with `.strip().lower()`.
* **Stop Anytime with `exit`:** Typing `exit` during a question set stops that set and prints your current score and how many questions you tried.
* **Score Storage:** Saves starting test info to `db.txt` and stores/updates test scores and percentages in MongoDB (`my_database.my_collection`).

---

## 4. How the Program Flows

Here is the full path of how the code runs when a student starts it:

```text
+-------------------------------------------------------------------+
|                        Start & Name Input                         |
|  - Prints < YashDevelopers/> banner for Class 10 SST, Math, Sci  |
|  - Asks for `name` -> cleans with strip().lower()                 |
|  - Blank name -> prints error message and exits                   |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                  Check MongoDB (my_database.my_collection)      |
|  - Looks up collection.find_one({'name': name})                   |
|  - No record or test_taken is False -> runs initiall_test()       |
|  - test_taken is True -> reads saved `score` and `strength`       |
+---------------------------------+---------------------------------+
                                  |
         +------------------------+------------------------+
         |                        |                        |
         v                        v                        v
+-----------------+      +-----------------+      +-----------------+
| strength:       |      | strength:       |      | strength:       |
| "strong"        |      | "medium"        |      | "weak"          |
|                 |      |                 |      |                 |
| - Goes straight |      | - Choose 1 to   |      | - Runs Easy set |
|   to Hard set   |      |   skip Easy or  |      |   (retry if     |
| - One retry if  |      |   2 to skip     |      |    < 33%)       |
|   score < 33%   |      |   Medium        |      | - Runs Medium   |
|                 |      | - Retries & next|      |   set (retry if |
|                 |      |   set steps     |      |    < 33%)       |
|                 |      |                 |      | - Runs Hard set |
|                 |      |                 |      |   (retry loop   |
|                 |      |                 |      |    if < 33%)    |
+--------+--------+      +--------+--------+      +--------+--------+
         |                        |                        |
         +------------------------+------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|             Question Runner & Score Saver                         |
|  - Reads questions from `question.json`                           |
|  - Reads typed answer or `exit`                                   |
|  - Checks match with get_similarity() [ratio >= 0.75]             |
|  - Updates score, left count, and MongoDB using $push             |
+-------------------------------------------------------------------+
```

---

## 5. Project Files & Data Format

Keep these files organized in your project folder:

| File / Folder | Type | What It Does |
| --- | --- | --- |
| Main Python file (for example `main.py` or `exam_cli.py`) | Python Code | Runs answer matching, the 15-question starting test, level selection, Easy/Medium/Hard sets, MongoDB connection, and the main menu loop. |
| `question.json` | JSON Data | Holds a list with `dup_test_q` (starting test questions) and difficulty groups (`arr1` through `arr20`). |
| `db.txt` | Text Log | Opened in append mode (`'a'`) inside `initiall_test()` to save initial test data locally. Do not upload real user data to public GitHub. |
| `.gitignore` | Git File | Keeps `db.txt`, `__pycache__/`, virtual environments, and secret files out of Git commits. |
| `README.md` | Guide File | Explains what the tool is, how to use it, how rules work, and how to set it up. |

### Sample Shape of `question.json`

The program loads `question.json` as a list (`data`). It reads `data[0]['dup_test_q']` for the starting test, and loops over items to collect `arr1` through `arr20`:

```json
[
  {
    "dup_test_q": [
      {
        "question": "What is the SI unit of electric current?",
        "answer": "ampere"
      },
      {
        "question": "Name the gas plants take in for photosynthesis.",
        "answer": "carbon dioxide"
      }
    ],
    "arr1": [
      {
        "question": "Sample Easy Question 1 (arr1)",
        "answer": "sample answer 1"
      }
    ],
    "arr8": [
      {
        "question": "Sample Medium Question 1 (arr8)",
        "answer": "sample answer 8"
      }
    ],
    "arr15": [
      {
        "question": "Sample Hard Question 1 (arr15)",
        "answer": "sample answer 15"
      }
    ]
  }
]
```

**Note on `getting_score()`:** Inside `getting_score()`, `data[0]["dup_test_q"].pop(0)` removes each question from the loaded list in memory as you answer it. Because the code does not overwrite `question.json` on disk, the file itself stays safe for the next run.

---

## 6. How to Use the Tool Step by Step

Follow these steps to run and use the program on your computer.

### Step 1: Start Local MongoDB

Make sure MongoDB is running on your computer at `mongodb://localhost:27017/` (the address set in the script). If MongoDB is turned off, database reads and writes will fail with a connection error.

### Step 2: Open Terminal in Your Project Folder and Run the Script

Open your terminal or command prompt in the folder that holds your `.py` file and `question.json`, then run:

```bash
python main.py
```

(Change `main.py` to match your actual Python file name.)

### Step 3: Read the Welcome Banner and Enter Your Name

When the program starts, it prints:

```plaintext
---- Developed By < YashDevelopers/> ----
This is ultimate exam pack, for SST, MATH's and SCIENCE of class 10h
If you can finish this whole programm in 4 hours you're done
Don't leave in between this programme doesn't have memory

Enter your name:
```

Type your name and press Enter.

* The code runs `.strip().lower()` on your input, so `"Aarav"`, `" aarav "`, and `"AARAV"` are all treated as `"aarav"`.
* If you press Enter with nothing typed (`""`), it prints `Error: Name not found exiting programm` and closes the program.

### Step 4: Take the 15-Question Starting Test (New Users)

If your name is not in MongoDB (`user == None`) or `user['test_taken']` is `False`, the program starts `initiall_test(name, get_strength)`:

* It opens `question.json` and loops through `data[0]['dup_test_q']`.
* For each question, it shows:
  * How many questions are left (`Questions left: ...`)
  * The question text
* You type your answer at `Enter your answer: ` and press Enter.
* `get_similarity(user_ans, computer_ans)` checks if the match score is `0.75` or higher:
  * `0.75` or higher: prints `Correct answer!` and adds 1 point.
  * Below `0.75`: prints `wrong answer` and adds 0 points.

After the starting test ends, `get_strength()` picks your level (`weak`, `medium`, or `strong`), prints it, appends the record to `db.txt`, and inserts it into MongoDB (`collection.insert_one(user_score_strength)`).

Next, the program loads your saved user record from MongoDB and moves into the `match user['test_taken']:` case `True:` section.

### Step 5: Complete Your Level Path (strong, medium, or weak)

Based on your starting strength, the program guides you through your practice sets:

**If `strong`:**

* Skips Easy and Medium and goes straight to `hard_set_q()`.
* Calculates `hard_percentage_c = (hard_score_c / 60) * 100` and pushes `hard_score` and `hard_percentage` to MongoDB.
* If percentage is below `33%`, it gives one retry (`hard_set_q()`). If the second try is also below `33%`, it tells you to rest and come back later; otherwise it says well done and ends the loop.

**If `medium`:**

* Prints your starting score and `medium` tag.
* Asks you to pick a skip option:
  * `1` -> Skips Easy; runs `med_set_q()`, saves score and percentage, offers a retry if below `33%`, then runs `hard_set_q()`, saves score and percentage, and finishes.
  * `2` -> Skips Medium (and skips Hard in the current `case '2':` branch); runs `easy_set_q()`, saves score and percentage, and if below `33%`, runs a retry `easy_set_q()`, saves again, and finishes.

**If `weak`:**

* Starts with `easy_set_q()` -> saves `easy_score` and `easy_percentage` -> runs a second Easy set if below `33%`.
* Moves to `med_set_q()` -> saves `med_score` and `med_percentage` -> runs a second Medium set if below `33%`.
* Moves to `hard_set_q()` -> saves `hard_score` and `hard_percentage` -> if below `33%`, asks in a loop (yes or no) if you want to try the hard test again.

### Step 6: Leaving a Question Set Early with `exit`

While answering `easy_set_q()`, `med_set_q()`, or `hard_set_q()`, you can type `exit` at `Enter your answer (exit for exit): `. When you do, it prints your current score and how many questions you attempted before stopping that set.

---

## 7. 15-Question Starting Test & Level Rules

The starting test checks your baseline readiness so you do not waste time on questions that are way too easy or way too hard for where you stand right now.

### How `get_strength()` Sets Your Level

After `getting_score()` returns your score out of 15, `get_strength()` uses these rules:

| Starting Score | Strength Label | Meaning |
| --- | --- | --- |
| 15 | `strong` | Full score on the starting test; jumps straight to Hard questions. |
| 10 to 14 (`score < 15` and `score >= 10`) | `medium` | Solid middle level; lets you choose which level to skip (1 for Easy or 2 for Medium). |
| Below 10 (`score < 10`) | `weak` | Needs step-by-step practice starting from Easy, then Medium, then Hard. |

### Initial Record Saved After the Starting Test

In `initiall_test()`, the program builds this dictionary:

```python
user_score_strength = {
    'name': name,
    'score': score,
    'strength': strength,
    "test_taken": True
}
```

It appends that dictionary as text into `db.txt` and inserts it into the MongoDB collection `my_collection`.

---

## 8. How Difficulty Paths Work (Weak, Medium, Strong)

Each level pulls questions from specific `arr` keys inside `question.json`:

* **Easy (`easy_set_q()`)**: Reads keys `arr1` through `arr7` (`range(1, 8)`).
* **Medium (`med_set_q()`)**: Reads keys `arr8` through `arr14` (`range(8, 15)`).
* **Hard (`hard_set_q()`)**: Reads keys `arr15` through `arr20` (`range(15, 21)`).

### Summary of All Three Paths

| Starting Level | First Set | Choice / Retry Rules | Later Sets |
| --- | --- | --- | --- |
| `strong` | Hard (`hard_set_q()`) | Retries Hard once if percentage is `< 33%`. | None (ends after Hard or retry). |
| `medium` (Choice 1) | Medium (`med_set_q()`) | Skips Easy; asks to retry Medium if `< 33%`. | Runs Hard (`hard_set_q()`) next, then finishes. |
| `medium` (Choice 2) | Easy (`easy_set_q()`) | Skips Medium; retries Easy once if `< 33%`. | Finishes after Easy / Easy retry in current code. |
| `weak` | Easy (`easy_set_q()`) | Retries Easy once if `< 33%`. | Runs Medium (with retry if `< 33%`), then Hard (with yes/no retry loop if `< 33%`). |

---

## 9. How Answer Checking Works (`difflib.SequenceMatcher`)

Objective answers typed by hand often have small differences—like extra spaces, capital letters, or a tiny spelling slip. Exact matching (`user_ans == computer_ans`) can mark a mostly right answer wrong.

Here is how `get_similarity(user_ans, computer_ans)` handles it:

```python
def get_similarity(user_ans, computer_ans):
    user_ans = user_ans.strip().lower()
    computer_ans = computer_ans.strip().lower()
    matcher = SequenceMatcher(None, user_ans, computer_ans)

    if matcher.ratio() >= 0.75:
        return True
    else:
        return False
```

### Why 0.75 Works Well for Practice

* **Removes space and case differences:** `.strip().lower()` cleans leading/trailing spaces and uppercase/lowercase differences before comparing.
* **Forgives small typos:** A ratio of `0.75` or higher means at least 75% of the character sequence matches, so a minor spelling slip does not block progress.
* **Zero cost and instant speed:** Everything runs locally in Python with no internet call, no API key, and no delay.

---

## 10. How Scores Are Saved in MongoDB and `db.txt`

The project uses MongoDB as its main database for student records:

* **Connection URI:** `mongodb://localhost:27017/`
* **Database Name:** `my_database`
* **Collection Name:** `my_collection`

### How Updates Work During Practice

After each set (`easy_set_q()`, `med_set_q()`, `hard_set_q()`), the script calculates a percentage and calls `collection.update_one({"name": name}, {"$push": {...}})`.

Using `$push` appends new scores and percentages into arrays on the student's document so multiple attempts can be tracked over time.

### What About `db.txt`?

During `initiall_test()`, the program also writes `str(user_score_strength)` into `db.txt`. Think of `db.txt` as a simple local backup log for initial test runs—and keep it out of public GitHub repositories so student names and scores stay private.

---

## 11. The 4-Hour Sprint & "No Memory" Rule

The startup message states:

> "If you can finish this whole programm in 4 hours you're done"  
> "Don't leave in between this programme doesn't have memory"

### Why This Design Choice Matters

* **Time-boxed focus:** A 4-hour block gives enough time to work through your assigned question sets without dragging one practice session across three days.
* **No mid-session resume state:** Because live question progress inside a round is kept in memory rather than saved after every single question, closing out halfway means starting that round fresh. That pushes you to stay focused while the session is open.
* **Long-term score history stays in MongoDB:** While live in-round step position is not saved mid-question, your completed test results are stored in MongoDB.

---

## 12. Setup & Installation Guide

### What You Need Before Starting

* **Python 3.10+:** The script uses `match` / `case` statements, which were added in Python 3.10.
* **`pymongo` package:** Needed so Python can connect to MongoDB.
* **MongoDB Community Server** (or local MongoDB service): Running on `localhost:27017`.
* **`question.json`:** Placed in the same folder as your Python script.

### Install Dependencies

Open your terminal and install `pymongo`:

```bash
pip install pymongo
```

(Note: `json` and `difflib` are already built into Python's standard library, so you do not need to `pip install` them.)

### Run the Script

```bash
python main.py
```

---

## 13. How to Upload to GitHub

You can save your project to GitHub directly from your web browser without typing Git commands in the terminal.

### Step 1: Create a New Repository on GitHub

* Go to https://github.com/new and log in.
* Enter a **Repository name**, such as `class10-objective-exam-cli`.
* Add a clear **Description**, such as:

> A Python and MongoDB command-line test-prep tool for Class 10 Science, Math, and SST that helps students practice objective questions using a 15-question diagnostic, adaptive difficulty sets, SequenceMatcher grading, and MongoDB score tracking.

* Choose **Private** (recommended if your questions or notes are private/paid).
* Click **Create repository**.

### Step 2: Upload Your Files in the Browser

* On the new repository page, click **uploading an existing file**.
* Drag and drop your `.py` file and `question.json` into the upload box.
* Do **not** upload `db.txt` if it contains student test data.

### Step 3: Add Commit Details and Save

* Scroll down to **Commit changes**.
* Enter a **Commit title**, such as: `Add Class 10 objective question practice CLI and question bank`.
* Enter a **Description** explaining what was uploaded.
* Click **Commit changes**.

---

## 14. How to Practice Science, Math, and SST Effectively

To get real exam value out of the objective questions in `question.json`:

* **Science:** Practice exact names of laws, units, chemical terms, reactions, and organ/cell functions. Write answers cleanly without guessing wild spellings.
* **Math:** Drill key formulas, identities, theorem names, and quick numerical/short answers. Keep scratch paper next to your keyboard for fast calculations.
* **SST:** Group facts by chapter and topic—dates, leaders, movements, soil/crop/resource terms, constitutional terms, and economic concepts—so you do not mix up similar names.
* **Review wrong answers right away:** Whenever you see `wrong answer`, note the topic so you can review that concept before your next sprint.

---

## 15. Common Issues & Code Notes to Watch

If you run or edit the code, keep these details in mind:

* **MongoDB connection refused:** Start your local MongoDB service first and confirm it is listening on `mongodb://localhost:27017/`.
* **Missing `question.json` or wrong key names:** Make sure `question.json` is in the same folder as the `.py` file and contains `dup_test_q` plus the `arr1`–`arr20` keys expected by the functions.
* **Percentage denominators (60 and 70):** Hard percentage uses `/ 60`, while Easy and Medium percentages use `/ 70`. Make sure the number of questions in your `question.json` sets matches what you expect for those denominators.
* **Inconsistent field names on retries:** In a few places in the code, retry pushes use keys like `med_score2` / `med_percentage2` or push `med_percentage2` into `med_percentage`. Keep your field names consistent if you later build reports or charts from MongoDB.
* **Typos in printed messages:** User-facing strings like `"initiall_test"` or `"programme"` appear in existing print statements; you can clean those up anytime without changing how the logic works.

---

## 16. Roadmap: From CLI Sprint Tool to Teacher-Upload Web Portal

This CLI engine is the first step toward a larger study system:

* **Phase 1 (Current):** Local Python + MongoDB CLI tool for Class 10 Science, Math, and SST objective question practice with 15-question strength routing and SequenceMatcher grading.
* **Phase 2 (Repo & Cleanups):** Version control on GitHub, cleaner `.gitignore` rules, and tidier question/score data structure.
* **Phase 3 (Teacher-Upload Web Portal):** A web app where only verified teachers (`role: "teacher"`) can upload and manage questions for students, turning a personal CLI sprint script into a shared classroom and exam-prep platform.
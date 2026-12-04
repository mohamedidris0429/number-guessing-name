# NUMBER GUESSING GAME — ACADEMIC PROJECT REPORT

**SIR ISAAC NEWTON COLLEGE OF ENGINEERING AND TECHNOLOGY**
Pappakovil – Nagapattinam
**Skill Development Cell**
Problem-Solving Activity 1

| Field | Details |
|---|---|
| Student Name | ______________________________ |
| Register Number | ______________________________ |
| Department & Year | Electronics and Communication Engineering · I Year |
| Programming Language | Python 3 |
| Web Framework | Streamlit |
| Software / IDE | Visual Studio Code |
| Report Date | ______________________________ |

---

## 1. Introduction

Problem solving is the heart of programming. A Number Guessing Game is a small but complete example of how a real program takes input, makes decisions, repeats work and shows results. The computer generates a secret number that the player cannot see, the player keeps guessing, and the program guides the player with "higher" and "lower" hints until the number is found.

This project develops the classic Number Guessing Game as a **browser-based interactive application** using **Python** and **Streamlit**. Python remains the primary language: every rule of the game — random number generation, comparison, attempts, hints, scoring, statistics and persistence — is written in Python. Streamlit only presents those Python functions through a modern web interface, so the program can be demonstrated easily during evaluation.

The application also goes beyond the basic task. It adds three difficulty levels, a live timer, a scoring system, a limited hint system, a replay system, a statistics dashboard and saved best scores. All of these are implemented with simple, beginner-friendly Python that a first-year engineering student can read, explain and modify.

---

## 2. Activity Title

**Number Guessing Game — Programming Logic and Problem-Solving Challenge**

---

## 3. Objective of the Game

The objective is to guess the secret number that the computer generates randomly within a fixed range. After every guess the program says whether the secret number is higher or lower. The player continues until the number is guessed or the attempt limit is reached, and the program then reports the total number of attempts, the time taken and the score.

---

## 4. Programming Language and Tools Used

| Item | Detail |
|---|---|
| Programming Language | Python 3 (3.10 or newer recommended) |
| Web Framework | Streamlit (browser interface) |
| Random Numbers | Python built-in `random` module |
| Data Storage | Streamlit session state (live game) + `data/scores.json` (best scores) |
| Styling | Custom CSS inside the Streamlit app |
| IDE | Visual Studio Code |
| Browser | Chrome / Edge / Firefox |
| Testing | Python self-test (`python game_logic.py`) + Chromium automation against the running app |

> The college activity allows any one approved language. Python was selected, and the official task is fully satisfied. Streamlit was chosen by the student to present the Python game through a browser; the activity document does **not** require a web interface, and the game logic remains pure Python.

---

## 5. System Requirements

**Hardware**

- Any computer with 4 GB RAM or more
- 200 MB free disk space

**Software**

- Windows 10 / 11 (Linux and macOS also work)
- Python 3.10 or newer
- A modern web browser
- Streamlit (installed from `requirements.txt`)

---

## 6. Project Architecture

```
number_guessing_game/
│
├── app.py                      # Streamlit interface (screens, CSS, session state)
├── game_logic.py               # Pure Python game rules (no Streamlit code)
├── requirements.txt            # Python dependency list
├── README.md                   # Setup and run instructions
├── .streamlit/
│   └── config.toml             # dark theme settings
├── data/
│   └── scores.json             # saved best scores (persistent)
└── documentation/
    ├── project_report.md       # this report
    └── screenshots/            # genuine screenshots of the running application
```

**Separation of responsibilities**

- `game_logic.py` — the "brain": difficulties, random number generation, input validation, comparison, scoring, hints, best-score storage. It has no user interface code, so it can be tested from the terminal.
- `app.py` — the "face": Streamlit screens, CSS styling, session state, buttons and layout. It calls functions from `game_logic.py` and never invents game rules itself.

This separation is good practice: the rules can be reused in a console program, a web app or a mobile backend without rewriting them.

---

## 7. Explanation of Game Logic

1. The application opens on the **Welcome screen** with the college name, the game title, instructions and the statistics dashboard.
2. The player presses **Start Game** and chooses a **difficulty level**:
   - Easy — numbers 1–50, 15 attempts
   - Medium — numbers 1–100, 10 attempts
   - Hard — numbers 1–200, 8 attempts
3. When the round starts, `random.randint(low, high)` generates the **secret number**. A new number is generated for every round, so the game is never repeated.
4. The start time is recorded for the timer, and the attempt counter is set to zero.
5. In the **Main Game Dashboard** the player types a whole number and presses **Submit Guess**.
6. The guess is first **validated**:
   - Empty or non-numeric text → "Invalid input! Please enter a whole number."
   - A number outside the difficulty range (including 0) → "Out of range! …"
   - Invalid input does **not** use up an attempt.
7. A valid guess increases the attempt counter and is compared with the secret number:
   - guess < secret → **"Too Low! Try Again."**
   - guess > secret → **"Too High! Try Again."**
   - guess == secret → **"Congratulations! You Guessed It."**
8. The known range is narrowed after every hint, and after every wrong guess the range shown on screen shrinks (for example 1–49 after guessing 50).
9. The player may use up to **three hints**:
   1. whether the number is even or odd,
   2. a narrow number window,
   3. a lower-half or upper-half clue.
10. If the player guesses correctly, the round ends with a **Winning screen** showing attempts, time and score. If all attempts are used, a **Game Over screen** reveals the secret number.
11. The timer stops when the round ends. The score is calculated and, if it beats the stored record, it is saved to `data/scores.json`.
12. The player can **Play Again**, **Restart Current Game**, **Change Difficulty** or return **Home**. Every round updates the statistics.

### Scoring formula

```
score = base points × remaining attempts + max(0, 120 − elapsed seconds) × 2
```

| Difficulty | Base points | Attempts | Maximum score |
|---|---|---|---|
| Easy | 10 | 15 | 390 |
| Medium | 20 | 10 | 440 |
| Hard | 30 | 8 | 480 |

Efficient guessing is rewarded twice: fewer attempts leave more points, and a fast finish adds a time bonus.

---

## 8. Algorithm / Step-by-Step Procedure

```
START
1.  Import random, json, os (game_logic) and streamlit (app).
2.  Load saved best scores from data/scores.json.
3.  Display the welcome screen and instructions.
4.  Player presses Start Game.
5.  Player selects a difficulty; set low, high and max_attempts.
6.  secret = random.randint(low, high)
7.  attempts = 0; start_time = current time; hints_used = 0
8.  WHILE attempts < max_attempts:
      8.1 Read the player's guess.
      8.2 IF input is empty or not a whole number
              print "Invalid input! Please enter a whole number."
              CONTINUE
      8.3 IF guess < low OR guess > high
              print "Out of range! ..."
              CONTINUE
      8.4 attempts = attempts + 1
      8.5 IF guess < secret
              print "Too Low! Try Again."
              known range low = guess + 1
          ELSE IF guess > secret
              print "Too High! Try Again."
              known range high = guess - 1
          ELSE
              end_time = current time
              print "Congratulations! You Guessed It in attempts attempt(s)."
              score = base_points × (max_attempts − attempts) + time bonus
              IF score > saved best THEN save score to scores.json
              update statistics (played, won, attempts)
              GO TO step 10
      8.6 IF attempts = max_attempts
              end_time = current time
              print "Game Over! The secret number was secret."
              update statistics (played, lost, attempts)
9.  END WHILE
10. Show score summary / game over screen.
11. IF player presses Play Again → GO TO step 6
    ELSE IF player presses Change Difficulty → GO TO step 5
    ELSE IF player presses Home → GO TO step 3
12. STOP
```

---

## 9. Program Output Screenshots

All screenshots below were captured from the **running application** (Chromium browser, 1440 px wide) — none of them were drawn or edited.

### 9.1 Welcome / Landing screen

![Welcome screen](screenshots/01_welcome.png)

### 9.2 Game instructions

![Instructions](screenshots/02_instructions.png)

### 9.3 Difficulty selection

![Difficulty selection](screenshots/03_difficulty.png)

### 9.4 Main game dashboard

![Game dashboard](screenshots/04_game_dashboard.png)

### 9.5 Hint system in use

![Hint system](screenshots/05_hint.png)

### 9.6 Winning screen with score summary

![Winning screen](screenshots/06_win.png)

In this round the secret number was **75**. It was found in **2 attempts** and **8 seconds**, giving a score of **384** and a new personal best for Medium.

### 9.7 Game Over screen

![Game Over screen](screenshots/07_game_over.png)

### 9.8 Statistics dashboard and reset confirmation

![Statistics and reset](screenshots/08_reset_statistics.png)

---

## 10. Testing Results

The game logic was tested by running `python game_logic.py`, which checks random ranges, validation, comparison, scoring, hints and time bonuses. The full application was then executed with Streamlit and tested in a real Chromium browser by playing complete rounds and checking the screen after each action.

| # | Test Case | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Random number in range | Start Easy / Medium / Hard rounds | Secret inside the selected range | Medium secret was 75 (1–100); Easy badge showed 1–50 | Pass |
| 2 | Guess smaller than secret | Binary-search guess below secret | "Too Low! Try Again." | "Too Low! Try Again." shown | Pass |
| 3 | Guess greater than secret | Guess 50 when secret was 42 | "Too High! Try Again." | "Too High! Try Again." shown | Pass |
| 4 | Correct guess | Guess equal to secret | "Congratulations! You Guessed It." + attempts/time/score | Winning screen shown (75 found in 2 attempts, score 384) | Pass |
| 5 | Enter zero | 0 | "Out of range!" and no attempt used | Out-of-range message; attempt counter stayed at 1 | Pass |
| 6 | Enter above range | 999 / 101 | "Out of range!" and no attempt used | Out-of-range message; attempt counter unchanged | Pass |
| 7 | Enter invalid text | abc | "Invalid input!" and no attempt used | Invalid-input message; attempt counter unchanged | Pass |
| 8 | Reach maximum attempts | 10 wrong guesses (Medium) | "Game Over!" with secret revealed | Game Over screen with secret number | Pass |
| 9 | Restart current game | Restart Current Game | Attempts reset to 0, new secret, timer restarts | Attempts 0 of 15 after restart; feedback cleared | Pass |
| 10 | Switch difficulty | Change Difficulty → Play Easy | Easy range 1–50 with 15 attempts | Easy · 1–50 and "0 / 15" displayed | Pass |
| 11 | Use hints | Get Hint × 3 | Three different hints, then button disabled | Parity, window and half-range hints; button showed "Get Hint (0 left)" and was disabled | Pass |
| 12 | Attempt counter | Invalid inputs then one valid guess | Invalid input not counted; valid guess counted | Stayed at 0 for invalid inputs, became 1 after guess 50 | Pass |
| 13 | Score calculation | Medium win in 2 attempts, 8 s | 20 × 8 + 2 × 111 = 382–384 | Score displayed 384 (8.9 s elapsed) | Pass |
| 14 | Statistics | Play, win and lose rounds | Played/won/lost/win %/average/best update | 5 played, 1 won, 1 lost, 20 %, best 384 shown | Pass |
| 15 | Timer | Observe dashboard | Timer counts up, stops when round ends | Live timer counted 00:01 → 02:21, final time frozen on the result screen | Pass |
| 16 | Persistent best score | Reload the page | Best score survives restart | Medium best 384 still shown after reload (stored in `data/scores.json`) | Pass |
| 17 | Reset statistics | Check confirmation → Reset | Statistics and best scores cleared only after confirmation | Reset button disabled until checkbox checked; statistics cleared afterwards | Pass |

**Bugs found and fixed during testing**

1. The first version of the scoring self-test expected a score of 0 when all attempts were used in 0 seconds, but the time bonus correctly added 240 points. The test expectation was corrected to match the documented formula (no program bug).
2. The "Play Again" button automation initially failed because the button label contains an icon. This was a test-script selector problem, not an application bug.

No JavaScript errors, Python tracebacks or console errors appeared during the final test session.

---

## 11. Additional Features Implemented

| Feature | Description |
|---|---|
| Difficulty levels | Easy (1–50, 15 attempts), Medium (1–100, 10), Hard (1–200, 8) |
| Genuine randomness | `random.randint` creates a new secret for every round |
| Live timer | Updates every second; stops when the round ends |
| Time-based challenge | Finishing under 120 seconds earns a time bonus |
| Scoring system | Difficulty points × remaining attempts + time bonus |
| Hint system | Three limited hints: parity, narrow window, half-range |
| Input validation | Rejects text, empty input, zero and out-of-range numbers |
| Attempt counter | Counts only valid guesses and shows attempts left |
| Game statistics | Games played, won, lost, win %, average attempts, best score |
| Persistent best score | Saved per difficulty in `data/scores.json` |
| Replay system | Play Again, Restart Current Game, Change Difficulty, Home |
| Best score protection | Temporary-file write so a crash cannot corrupt the record |
| Reset with confirmation | Checkbox confirmation before statistics and best scores are cleared |
| Modern UI | Dark navy/charcoal theme with blue, cyan and violet gradients, cards, progress bar and responsive layout |

---

## 12. Explanation of Python Concepts Used

| Concept | Where it appears in the project |
|---|---|
| Variables and data types | `secret`, `guess`, `attempts`, `score` (int); `elapsed_seconds` (float); `status`, `feedback` (str); `DIFFICULTIES` (dict) |
| Random number generation | `random.randint(config["low"], config["high"])` in `new_secret()` |
| User input and output | Streamlit text input and buttons in `handle_guess()`; formatted messages on screen |
| Conditional statements | `if / elif / else` in `compare()`, `validate_guess()`, scoring and result screens |
| Looping statements | `while True` loops for rounds and replay; `for` loop in the self-test and statistics |
| Comparison operators | `<`, `>`, `<=`, `>=`, `==`, `!=` when comparing guesses and ranges |
| Logical operators | `not`, `and`, `or` in input validation and score conditions |
| Counters and attempt tracking | `attempts_used += 1`, `games_played += 1`, `hints_used += 1` |
| Functions | `new_secret()`, `validate_guess()`, `compare()`, `calculate_score()`, `get_hint()`, `start_game()`, `finish_round()` |
| Modules and imports | `import random`, `import json`, `import os`, `import streamlit as st`, `import game_logic as logic` |
| File handling / persistence | Reading and writing `data/scores.json` with `json.load` / `json.dump` |
| Dictionaries | Difficulty settings, saved best scores and session state defaults |

---

## 13. How to Run the Project (Windows CMD)

```bat
cd number_guessing_game
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

The browser opens at `http://localhost:8501`. Press `Ctrl + C` in the terminal to stop the server.

To check the pure Python logic without the browser:

```bat
python game_logic.py
```

Expected output: `All logic checks passed.`

---

## 14. Conclusion

The Number Guessing Game was successfully designed, implemented, tested and documented. The final application meets every mandatory requirement of the Skill Development Cell activity: it generates a genuinely random secret number, accepts player guesses, compares them, shows higher/lower hints, counts attempts, announces the winning message, handles invalid input and continues until the number is found or attempts run out.

The additional features — difficulty levels, timer, scoring, limited hints, statistics, replay and persistent best scores — show how a simple problem-solving exercise can grow into a complete interactive application while the code remains understandable. Building the project improved practical understanding of variables, conditions, loops, functions, random numbers, file handling and debugging, and gave useful experience in separating game logic from the user interface and in testing a program with real inputs.

---

## Appendix A — Complete Source Code: `game_logic.py`

```python
"""
game_logic.py
-------------
Pure Python game logic for the Number Guessing Game.

This module contains NO Streamlit code, so the rules can be tested from a
terminal on their own:

    python game_logic.py

Concepts demonstrated:
    variables and data types, random number generation, user input/output,
    conditional statements, loops, comparison operators, logical operators
    and counters / attempt tracking.
"""

import json
import os
import random

# ---------------------------------------------------------------------------
# Difficulty levels: range, attempt limit and base points per remaining attempt
# ---------------------------------------------------------------------------
DIFFICULTIES = {
    "Easy":   {"low": 1, "high": 50,  "attempts": 15, "base_points": 10},
    "Medium": {"low": 1, "high": 100, "attempts": 10, "base_points": 20},
    "Hard":   {"low": 1, "high": 200, "attempts": 8,  "base_points": 30},
}

# Hint system: only a limited number of hints are allowed per round
HINT_LIMIT = 3

# Time-based challenge: finishing under this many seconds earns a time bonus
TIME_BONUS_TARGET = 120
POINTS_PER_SECOND_SAVED = 2

# Best scores are stored in a local JSON file next to this module
SCORES_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "scores.json"
)


# ---------------------------------------------------------------------------
# Random number generation
# ---------------------------------------------------------------------------
def new_secret(difficulty):
    """Generate a genuine random secret number for the given difficulty."""
    config = DIFFICULTIES[difficulty]
    return random.randint(config["low"], config["high"])


# ---------------------------------------------------------------------------
# Input validation and comparison
# ---------------------------------------------------------------------------
def validate_guess(raw, difficulty):
    """
    Validate raw player input.

    Returns (ok, guess, message):
        ok      -> True when the input is a valid whole number inside the range
        guess   -> the integer guess, or None when invalid
        message -> a helpful error message when invalid, otherwise ""
    """
    raw = str(raw).strip()
    config = DIFFICULTIES[difficulty]

    # Logical operators: reject empty text and anything that is not digits
    if raw == "" or not raw.isdigit():
        return False, None, "Invalid input! Please enter a whole number."

    guess = int(raw)
    if guess < config["low"] or guess > config["high"]:
        return (
            False,
            None,
            f"Out of range! Enter a number between {config['low']} and {config['high']}.",
        )
    return True, guess, ""


def compare(secret, guess):
    """Compare the guess with the secret number and return the result."""
    if guess < secret:
        return "low"
    if guess > secret:
        return "high"
    return "correct"


# ---------------------------------------------------------------------------
# Scoring: remaining attempts + time bonus
# ---------------------------------------------------------------------------
def max_time_bonus():
    """Maximum possible time bonus for finishing instantly."""
    return TIME_BONUS_TARGET * POINTS_PER_SECOND_SAVED


def calculate_score(difficulty, attempts_used, elapsed_seconds):
    """
    Score = base points x remaining attempts + time bonus.

    The time bonus rewards fast rounds; efficient guessing is rewarded twice
    because fewer attempts leave more points on the table.
    """
    config = DIFFICULTIES[difficulty]
    remaining = max(config["attempts"] - attempts_used, 0)
    time_bonus = max(0, TIME_BONUS_TARGET - int(elapsed_seconds)) * POINTS_PER_SECOND_SAVED
    return config["base_points"] * remaining + time_bonus


def max_score(difficulty):
    """Best possible score for a difficulty (instant win)."""
    config = DIFFICULTIES[difficulty]
    return config["base_points"] * config["attempts"] + max_time_bonus()


# ---------------------------------------------------------------------------
# Hint system (limited to HINT_LIMIT hints per round)
# ---------------------------------------------------------------------------
def get_hint(secret, low, high, hints_used):
    """
    Return the next hint for the current known range.

    hints_used is how many hints have already been used (0-based), so the
    first hint is parity, the second is a narrow number window and the third
    is a lower/upper-half clue.
    """
    if hints_used >= HINT_LIMIT:
        return "No hints remaining."

    if hints_used == 0:
        parity = "even" if secret % 2 == 0 else "odd"
        return f"The secret number is {parity}."

    if hints_used == 1:
        near_low = max(low, secret - 10)
        near_high = min(high, secret + 10)
        return f"The secret number lies between {near_low} and {near_high}."

    midpoint = (low + high) // 2
    if secret <= midpoint:
        return f"The secret number is in the lower half: {low} to {midpoint}."
    return f"The secret number is in the upper half: {midpoint + 1} to {high}."


# ---------------------------------------------------------------------------
# Persistent best scores (data/scores.json)
# ---------------------------------------------------------------------------
def load_best_scores():
    """Read the saved best scores. Returns {} when no file exists or it is bad."""
    if not os.path.exists(SCORES_FILE):
        return {}
    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        # A damaged file must not break the game - start from an empty record
        return {}


def save_best_score(difficulty, score, attempts, seconds):
    """
    Save a new best score only when it beats the stored record.

    The file is written to a temporary file first and then replaced, so a
    normal rerun or a crash cannot leave scores.json half-written.
    """
    scores = load_best_scores()
    previous = scores.get(difficulty)

    if previous is None or score > previous.get("score", 0):
        scores[difficulty] = {
            "score": int(score),
            "attempts": int(attempts),
            "seconds": round(float(seconds), 1),
        }
        os.makedirs(os.path.dirname(SCORES_FILE), exist_ok=True)
        temporary = SCORES_FILE + ".tmp"
        with open(temporary, "w", encoding="utf-8") as handle:
            json.dump(scores, handle, indent=2)
        os.replace(temporary, SCORES_FILE)

    return scores


def reset_best_scores():
    """Delete the saved best scores and return an empty record."""
    os.makedirs(os.path.dirname(SCORES_FILE), exist_ok=True)
    with open(SCORES_FILE, "w", encoding="utf-8") as handle:
        json.dump({}, handle, indent=2)
    return {}


# ---------------------------------------------------------------------------
# Terminal self-test: python game_logic.py
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("game_logic self-test")
    print("-" * 40)

    assert new_secret("Easy") in range(1, 51)
    assert new_secret("Medium") in range(1, 101)
    assert new_secret("Hard") in range(1, 201)

    assert validate_guess("42", "Medium") == (True, 42, "")
    assert validate_guess("abc", "Medium")[0] is False
    assert validate_guess("", "Medium")[0] is False
    assert validate_guess("0", "Medium")[0] is False
    assert validate_guess("101", "Medium")[0] is False

    assert compare(50, 10) == "low"
    assert compare(50, 90) == "high"
    assert compare(50, 50) == "correct"

    assert calculate_score("Medium", 10, 120) == 0
    assert calculate_score("Medium", 10, 0) == 240
    assert calculate_score("Medium", 0, 0) == 440
    assert max_score("Easy") == 390
    assert max_score("Medium") == 440
    assert max_score("Hard") == 480

    parity_hint = get_hint(42, 1, 100, 0)
    assert "even" in parity_hint
    assert "32" in get_hint(42, 1, 100, 1)
    assert "lower half" in get_hint(42, 1, 100, 2)
    assert get_hint(42, 1, 100, 3) == "No hints remaining."

    print("All logic checks passed.")

```

## Appendix B — Complete Source Code: `app.py`

```python
"""
app.py
------
Streamlit presentation layer for the Number Guessing Game.

Run with:
    streamlit run app.py

All game rules live in game_logic.py; this file only handles the screens,
session state, styling and user interaction.
"""

import time

import streamlit as st

import game_logic as logic

COLLEGE = "SIR ISAAC NEWTON COLLEGE OF ENGINEERING AND TECHNOLOGY"
COLLEGE_SUB = "Pappakovil – Nagapattinam · Skill Development Cell"
ACTIVITY = "Problem-Solving Activity 1"

st.set_page_config(
    page_title="Number Guessing Game | SINCET",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background:
        radial-gradient(1100px 620px at 8% -12%, rgba(56, 189, 248, 0.16), transparent 60%),
        radial-gradient(900px 520px at 108% 0%, rgba(139, 92, 246, 0.18), transparent 55%),
        linear-gradient(160deg, #060913 0%, #0a1022 45%, #0c0e1d 100%);
    color: #e8edff;
    font-family: 'Inter', sans-serif;
}
#MainMenu, footer, [data-testid="stToolbar"] { visibility: hidden; height: 0; }
[data-testid="stHeader"] { background: transparent; }
.block-container { padding: 1.8rem 1.2rem 3.5rem; max-width: 1180px; }

h1, h2, h3, h4, .hero-title, .game-title {
    font-family: 'Space Grotesk', sans-serif;
    letter-spacing: -0.03em;
}

.eyebrow {
    font-size: 0.72rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #7dd3fc;
    font-weight: 600;
}

.hero {
    border: 1px solid rgba(120, 160, 255, 0.18);
    background: linear-gradient(150deg, rgba(17, 26, 52, 0.92), rgba(10, 15, 30, 0.85));
    border-radius: 26px;
    padding: 3rem 2.4rem;
    box-shadow: 0 30px 80px rgba(4, 8, 20, 0.6);
}
.hero-title {
    font-size: clamp(2.4rem, 6vw, 4rem);
    line-height: 1.02;
    margin: 0.8rem 0 1rem;
    color: #f4f7ff;
}
.hero-title span {
    background: linear-gradient(100deg, #38bdf8, #818cf8 45%, #c084fc);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.hero-sub {
    color: #9fb0d5;
    font-size: 1.02rem;
    max-width: 48rem;
    line-height: 1.65;
}

.chips { display: flex; flex-wrap: wrap; gap: 0.55rem; margin-top: 1.5rem; }
.chips span {
    font-size: 0.8rem;
    color: #b9c9ee;
    background: rgba(56, 189, 248, 0.08);
    border: 1px solid rgba(96, 165, 250, 0.22);
    border-radius: 999px;
    padding: 0.4rem 0.85rem;
}

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 1rem;
    margin-bottom: 1.2rem;
}
.game-title { font-size: clamp(1.7rem, 4vw, 2.4rem); margin: 0.35rem 0 0; }
.badge {
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.2), rgba(139, 92, 246, 0.24));
    border: 1px solid rgba(96, 165, 250, 0.35);
    border-radius: 999px;
    padding: 0.5rem 1rem;
    color: #dcecff;
    font-size: 0.82rem;
    white-space: nowrap;
}

.stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 0.8rem;
    margin: 0 0 1.2rem;
}
.stat {
    background: rgba(15, 24, 46, 0.8);
    border: 1px solid rgba(110, 150, 240, 0.16);
    border-radius: 16px;
    padding: 0.9rem 1.1rem;
}
.stat .label {
    color: #8397bd;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.stat .value {
    color: #f2f6ff;
    font-size: 1.3rem;
    font-weight: 600;
    font-family: 'Space Grotesk', sans-serif;
    margin-top: 0.2rem;
}

.feedback {
    border-radius: 16px;
    padding: 1.1rem 1.3rem;
    font-size: 1.08rem;
    font-weight: 600;
    border: 1px solid rgba(120, 160, 255, 0.22);
    background: rgba(18, 28, 52, 0.85);
    margin-bottom: 0.9rem;
}
.feedback.low { border-color: rgba(56, 189, 248, 0.5); color: #7dd3fc; }
.feedback.high { border-color: rgba(251, 146, 60, 0.5); color: #fdba74; }
.feedback.warn { border-color: rgba(248, 113, 113, 0.5); color: #fca5a5; }

.card {
    background: rgba(15, 24, 46, 0.72);
    border: 1px solid rgba(110, 150, 240, 0.16);
    border-radius: 20px;
    padding: 1.3rem 1.4rem;
    margin-bottom: 0.9rem;
}
.card-title {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600;
    font-size: 1.02rem;
    color: #eaf2ff;
    margin-bottom: 0.3rem;
}
.card-note { color: #8fa2c9; font-size: 0.88rem; line-height: 1.55; }
.card-note strong { color: #dbe6ff; }

.timer {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    color: #eaf2ff;
    text-align: center;
    background: linear-gradient(150deg, rgba(56, 189, 248, 0.12), rgba(139, 92, 246, 0.12));
    border: 1px solid rgba(96, 165, 250, 0.25);
    border-radius: 18px;
    padding: 0.9rem;
}

.hint {
    background: rgba(139, 92, 246, 0.1);
    border: 1px solid rgba(167, 139, 250, 0.3);
    border-radius: 14px;
    padding: 0.8rem 1rem;
    color: #ddd6fe;
    font-size: 0.92rem;
    line-height: 1.5;
    margin-bottom: 0.8rem;
}

.result {
    border-radius: 22px;
    padding: 1.8rem;
    margin-bottom: 1rem;
    border: 1px solid rgba(120, 160, 255, 0.22);
    background: rgba(13, 20, 40, 0.9);
}
.result.win {
    border-color: rgba(74, 222, 128, 0.45);
    background: linear-gradient(150deg, rgba(20, 44, 36, 0.85), rgba(12, 20, 34, 0.92));
}
.result.lose {
    border-color: rgba(248, 113, 113, 0.4);
    background: linear-gradient(150deg, rgba(44, 20, 26, 0.85), rgba(12, 20, 34, 0.92));
}
.result .emoji { font-size: 2.4rem; }
.result h2 { margin: 0.3rem 0 0.4rem; font-size: 1.7rem; color: #f6f9ff; }
.result p { color: #b8c7e8; margin: 0; }
.result-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
    gap: 0.7rem;
    margin-top: 1.1rem;
}
.result-grid div {
    background: rgba(10, 16, 32, 0.7);
    border: 1px solid rgba(120, 160, 255, 0.18);
    border-radius: 12px;
    padding: 0.7rem 0.8rem;
}
.result-grid span {
    display: block;
    color: #8fa2c9;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.result-grid strong {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.2rem;
    color: #f2f6ff;
}

.best-table { width: 100%; border-collapse: collapse; font-size: 0.9rem; margin-top: 0.4rem; }
.best-table th {
    text-align: left;
    color: #8397bd;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 0.45rem 0.6rem;
    border-bottom: 1px solid rgba(110, 150, 240, 0.16);
}
.best-table td {
    padding: 0.55rem 0.6rem;
    color: #dbe6ff;
    border-bottom: 1px solid rgba(110, 150, 240, 0.08);
}

.stButton > button {
    border-radius: 13px;
    padding: 0.7rem 1.1rem;
    font-weight: 600;
    font-family: 'Space Grotesk', sans-serif;
    color: #eaf2ff;
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.16), rgba(139, 92, 246, 0.2));
    border: 1px solid rgba(120, 160, 255, 0.32);
    transition: transform .15s ease, box-shadow .15s ease, border-color .15s ease;
}
.stButton > button:hover {
    transform: translateY(-1px);
    border-color: rgba(125, 211, 252, 0.75);
    box-shadow: 0 12px 28px rgba(56, 189, 248, 0.18);
    color: #ffffff;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #0ea5e9, #6366f1 55%, #a855f7);
    border: none;
    box-shadow: 0 12px 30px rgba(99, 102, 241, 0.35);
}
.stButton > button:disabled { opacity: 0.4; }

[data-testid="stTextInput"] input {
    background: rgba(9, 15, 30, 0.9);
    border: 1px solid rgba(120, 160, 255, 0.32);
    border-radius: 13px;
    color: #f2f6ff;
    font-size: 1.1rem;
    text-align: center;
    padding: 0.8rem 1rem;
}
[data-testid="stTextInput"] input:focus {
    border-color: #38bdf8;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.25);
}
[data-testid="stForm"] { border: none; padding: 0; }
[data-testid="stProgress"] > div > div > div > div {
    background: linear-gradient(90deg, #38bdf8, #818cf8, #a855f7);
}
[data-testid="stProgress"] > div > div { background: rgba(110, 150, 240, 0.12); }
[data-testid="stExpander"] {
    background: rgba(15, 24, 46, 0.6);
    border: 1px solid rgba(110, 150, 240, 0.16);
    border-radius: 16px;
}
[data-testid="stExpander"] summary { color: #cfe0ff; }
.stCheckbox label { color: #cfe0ff; }
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Session state helpers
# ---------------------------------------------------------------------------
def init_state():
    """Create every session key once so the app never reads a missing value."""
    defaults = {
        "screen": "welcome",          # welcome | difficulty | game
        "difficulty": "Medium",
        "secret": None,
        "attempts_used": 0,
        "max_attempts": 10,
        "low": 1,
        "high": 100,
        "start_time": None,
        "end_time": None,
        "elapsed": 0.0,
        "status": "idle",             # idle | playing | won | lost
        "feedback": "",
        "last_guess": None,
        "hints_used": 0,
        "hint_text": "",
        "score": 0,
        "new_best": False,
        "games_played": 0,
        "games_won": 0,
        "games_lost": 0,
        "total_attempts": 0,
        "best": logic.load_best_scores(),
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def format_time(seconds):
    """Format seconds as MM:SS for the timer display."""
    seconds = max(0, int(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


# ---------------------------------------------------------------------------
# Game state transitions
# ---------------------------------------------------------------------------
def start_game(difficulty):
    """Start a fresh round with a new random secret number."""
    config = logic.DIFFICULTIES[difficulty]
    st.session_state.difficulty = difficulty
    st.session_state.secret = logic.new_secret(difficulty)
    st.session_state.max_attempts = config["attempts"]
    st.session_state.attempts_used = 0
    st.session_state.low = config["low"]
    st.session_state.high = config["high"]
    st.session_state.start_time = time.time()
    st.session_state.end_time = None
    st.session_state.elapsed = 0.0
    st.session_state.status = "playing"
    st.session_state.feedback = ""
    st.session_state.last_guess = None
    st.session_state.hints_used = 0
    st.session_state.hint_text = ""
    st.session_state.score = 0
    st.session_state.new_best = False
    st.session_state.games_played += 1
    st.session_state.screen = "game"


def finish_round(won):
    """Close the current round, update statistics and save a best score."""
    st.session_state.end_time = time.time()
    elapsed = st.session_state.end_time - st.session_state.start_time
    st.session_state.elapsed = elapsed
    st.session_state.total_attempts += st.session_state.attempts_used
    st.session_state.status = "won" if won else "lost"

    if won:
        st.session_state.games_won += 1
        score = logic.calculate_score(
            st.session_state.difficulty, st.session_state.attempts_used, elapsed
        )
        previous_best = st.session_state.best.get(
            st.session_state.difficulty, {}
        ).get("score", 0)
        st.session_state.score = score
        st.session_state.new_best = score > previous_best
        st.session_state.best = logic.save_best_score(
            st.session_state.difficulty,
            score,
            st.session_state.attempts_used,
            elapsed,
        )
    else:
        st.session_state.games_lost += 1


def handle_guess(raw):
    """Validate, compare and record one guess."""
    if st.session_state.status != "playing":
        return

    ok, guess, message = logic.validate_guess(raw, st.session_state.difficulty)
    if not ok:
        # Invalid input never consumes an attempt
        st.session_state.feedback = message
        return

    # Counter and attempt tracking
    st.session_state.attempts_used += 1
    st.session_state.last_guess = guess
    result = logic.compare(st.session_state.secret, guess)

    if result == "correct":
        finish_round(True)
        st.session_state.feedback = (
            f"Congratulations! You Guessed It in "
            f"{st.session_state.attempts_used} attempt(s)."
        )
        return

    if result == "low":
        st.session_state.feedback = "Too Low! Try Again."
        st.session_state.low = max(st.session_state.low, guess + 1)
    else:
        st.session_state.feedback = "Too High! Try Again."
        st.session_state.high = min(st.session_state.high, guess - 1)

    if st.session_state.attempts_used >= st.session_state.max_attempts:
        finish_round(False)
        st.session_state.feedback = "Out of attempts!"


# ---------------------------------------------------------------------------
# Timer (updates once per second while the game is running)
# ---------------------------------------------------------------------------
def render_timer():
    start = st.session_state.get("start_time")
    if not start:
        st.markdown('<div class="timer">⏱ 00:00</div>', unsafe_allow_html=True)
        return
    end = st.session_state.get("end_time") or time.time()
    st.markdown(
        f'<div class="timer">⏱ {format_time(end - start)}</div>',
        unsafe_allow_html=True,
    )


if hasattr(st, "fragment"):
    timer_box = st.fragment(run_every=1.0)(render_timer)
else:  # pragma: no cover - fallback for older Streamlit versions
    timer_box = render_timer


# ---------------------------------------------------------------------------
# Shared sections: statistics and reset
# ---------------------------------------------------------------------------
def stats_html():
    played = st.session_state.games_played
    won = st.session_state.games_won
    lost = st.session_state.games_lost
    total_attempts = st.session_state.total_attempts
    win_pct = (won / played * 100) if played else 0.0
    avg_attempts = (total_attempts / played) if played else 0.0
    best = st.session_state.best
    best_overall = max((entry["score"] for entry in best.values()), default=0)

    rows = ""
    for name in logic.DIFFICULTIES:
        entry = best.get(name)
        if entry:
            rows += (
                f"<tr><td>{name}</td><td>{entry['score']}</td>"
                f"<td>{entry['attempts']}</td><td>{entry['seconds']:.1f}s</td></tr>"
            )
        else:
            rows += f"<tr><td>{name}</td><td>—</td><td>—</td><td>—</td></tr>"

    return f"""
    <div class="card">
      <div class="card-title">📊 Game statistics</div>
      <div class="stat-grid" style="margin:.9rem 0 0;">
        <div class="stat"><div class="label">Games played</div><div class="value">{played}</div></div>
        <div class="stat"><div class="label">Games won</div><div class="value">{won}</div></div>
        <div class="stat"><div class="label">Games lost</div><div class="value">{lost}</div></div>
        <div class="stat"><div class="label">Win %</div><div class="value">{win_pct:.0f}%</div></div>
        <div class="stat"><div class="label">Average attempts</div><div class="value">{avg_attempts:.1f}</div></div>
        <div class="stat"><div class="label">Best score</div><div class="value">{best_overall}</div></div>
      </div>
      <div class="card-note" style="margin-top:1rem;">
        Best score per difficulty — saved locally in <code>data/scores.json</code>
      </div>
      <table class="best-table">
        <tr><th>Difficulty</th><th>Best score</th><th>Attempts</th><th>Time</th></tr>
        {rows}
      </table>
    </div>
    """


def render_statistics():
    st.markdown(stats_html(), unsafe_allow_html=True)
    with st.expander("🧹 Reset statistics"):
        st.markdown(
            '<div class="card-note">Clears games played, wins, losses, attempts and the '
            "saved best scores in <code>data/scores.json</code>. This cannot be undone.</div>",
            unsafe_allow_html=True,
        )
        confirm = st.checkbox(
            "I understand and want to reset the statistics", key="reset_confirm"
        )
        if st.button("Reset statistics", disabled=not confirm):
            st.session_state.games_played = 0
            st.session_state.games_won = 0
            st.session_state.games_lost = 0
            st.session_state.total_attempts = 0
            st.session_state.best = logic.reset_best_scores()
            st.toast("Statistics and best scores have been reset.")
            st.rerun()


# ---------------------------------------------------------------------------
# Screen 1: Welcome / landing + instructions
# ---------------------------------------------------------------------------
def render_welcome():
    st.markdown(
        f"""
        <div class="hero">
          <div class="eyebrow">{COLLEGE}</div>
          <div class="eyebrow" style="color:#a5b4fc;margin-top:.35rem;">{COLLEGE_SUB} · {ACTIVITY}</div>
          <h1 class="hero-title">Number Guessing<br><span>Challenge</span></h1>
          <p class="hero-sub">
            Can you crack the computer's secret number? Every round creates a genuinely
            random number, gives you higher/lower clues, three hints and a live timer.
            Guess efficiently to earn a higher score — then beat your own best record.
          </p>
          <div class="chips">
            <span>🎲 Genuine random secret</span>
            <span>🎚️ Easy · Medium · Hard</span>
            <span>💡 3 hints per round</span>
            <span>⏱️ Live timer</span>
            <span>🏆 Saved best scores</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    if st.button("🚀 Start Game", type="primary"):
        st.session_state.screen = "difficulty"
        st.rerun()

    with st.expander("📖 How to Play · Game Instructions"):
        st.markdown(
            """
            1. Choose a difficulty level. Each level has its own number range and attempt limit.
            2. The computer generates a secret random number inside that range.
            3. Type a whole number and press **Submit Guess 🎯**.
            4. A guess below the secret shows **Too Low! Try Again.** A guess above it shows **Too High! Try Again.**
            5. Guessing correctly shows **Congratulations! You Guessed It.** with your attempts, time and score.
            6. You may use up to **3 hints** per round: even/odd, a narrow number window and a half-range clue.
            7. Guesses outside the range or text input are rejected without using an attempt.
            8. Finishing within the time target earns a time bonus. Your best score for each difficulty is saved.
            """
        )
        st.markdown(
            """
            | Difficulty | Range | Attempts | Maximum score |
            |---|---|---|---|
            | Easy | 1 – 50 | 15 | 390 |
            | Medium | 1 – 100 | 10 | 440 |
            | Hard | 1 – 200 | 8 | 480 |
            """
        )

    st.write("")
    render_statistics()


# ---------------------------------------------------------------------------
# Screen 2: Difficulty selection
# ---------------------------------------------------------------------------
def render_difficulty():
    st.markdown(
        f"""
        <div class="topbar">
          <div>
            <div class="eyebrow">{COLLEGE}</div>
            <h1 class="game-title">Choose your difficulty</h1>
            <p class="hero-sub" style="margin:.45rem 0 0;">
              Every level generates its own random secret number and attempt limit.
            </p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    columns = st.columns(3, gap="large")
    for column, (name, config) in zip(columns, logic.DIFFICULTIES.items()):
        with column:
            st.markdown(
                f"""
                <div class="card" style="min-height:220px;">
                  <div class="card-title" style="font-size:1.35rem;">{name}</div>
                  <div class="card-note">
                    Range <strong>{config['low']} – {config['high']}</strong><br>
                    Attempts <strong>{config['attempts']}</strong><br>
                    Maximum score <strong>{logic.max_score(name)}</strong>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(f"Play {name}", key=f"play_{name}"):
                start_game(name)
                st.rerun()

    if st.button("⬅ Back to Home"):
        st.session_state.screen = "welcome"
        st.rerun()

    st.write("")
    render_statistics()


# ---------------------------------------------------------------------------
# Screen 3: Main game dashboard + win / game over screens
# ---------------------------------------------------------------------------
def render_win():
    difficulty = st.session_state.difficulty
    best = st.session_state.best.get(difficulty, {})
    badge = (
        '<div class="chips"><span>🏆 New personal best!</span></div>'
        if st.session_state.new_best
        else ""
    )
    st.markdown(
        f"""
        <div class="result win">
          <div class="emoji">🎉</div>
          <h2>Congratulations! You Guessed It.</h2>
          <p>The secret number was <strong>{st.session_state.secret}</strong>, found in
          <strong>{st.session_state.attempts_used}</strong> attempt(s).</p>
          <div class="result-grid">
            <div><span>Attempts</span><strong>{st.session_state.attempts_used} / {st.session_state.max_attempts}</strong></div>
            <div><span>Time</span><strong>{format_time(st.session_state.elapsed)}</strong></div>
            <div><span>Score</span><strong>{st.session_state.score}</strong></div>
            <div><span>Best ({difficulty})</span><strong>{best.get("score", "—")}</strong></div>
          </div>
          {badge}
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🔄 Play Again", type="primary"):
        start_game(difficulty)
        st.rerun()


def render_loss():
    st.markdown(
        f"""
        <div class="result lose">
          <div class="emoji">😅</div>
          <h2>Game Over!</h2>
          <p>The secret number was <strong>{st.session_state.secret}</strong>.
          You used all <strong>{st.session_state.max_attempts}</strong> attempts.</p>
          <div class="result-grid">
            <div><span>Attempts</span><strong>{st.session_state.attempts_used} / {st.session_state.max_attempts}</strong></div>
            <div><span>Time</span><strong>{format_time(st.session_state.elapsed)}</strong></div>
            <div><span>Difficulty</span><strong>{st.session_state.difficulty}</strong></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🔄 Play Again", type="primary"):
        start_game(st.session_state.difficulty)
        st.rerun()


def render_game():
    config = logic.DIFFICULTIES[st.session_state.difficulty]
    status = st.session_state.status
    attempts_left = max(
        st.session_state.max_attempts - st.session_state.attempts_used, 0
    )
    last_guess = st.session_state.last_guess or "—"

    st.markdown(
        f"""
        <div class="topbar">
          <div>
            <div class="eyebrow">{COLLEGE}</div>
            <h1 class="game-title">Number Guessing Game</h1>
          </div>
          <div class="badge">{st.session_state.difficulty} · {config['low']}–{config['high']}</div>
        </div>
        <div class="stat-grid">
          <div class="stat"><div class="label">Attempts used</div><div class="value">{st.session_state.attempts_used} / {st.session_state.max_attempts}</div></div>
          <div class="stat"><div class="label">Attempts left</div><div class="value">{attempts_left}</div></div>
          <div class="stat"><div class="label">Last guess</div><div class="value">{last_guess}</div></div>
          <div class="stat"><div class="label">Known range</div><div class="value">{st.session_state.low} – {st.session_state.high}</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.65, 1], gap="large")

    with left:
        if status == "won":
            render_win()
        elif status == "lost":
            render_loss()
        else:
            feedback = st.session_state.feedback
            if feedback:
                css_class = "feedback"
                if feedback.startswith("Too Low"):
                    css_class += " low"
                elif feedback.startswith("Too High"):
                    css_class += " high"
                elif feedback.startswith("Invalid") or feedback.startswith("Out"):
                    css_class += " warn"
                st.markdown(
                    f'<div class="{css_class}">{feedback}</div>', unsafe_allow_html=True
                )
            else:
                st.markdown(
                    """
                    <div class="card">
                      <div class="card-title">Make your first guess</div>
                      <div class="card-note">Type a whole number and press Submit Guess.
                      I will tell you whether the secret number is higher or lower.</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with st.form("guess_form", clear_on_submit=True):
                raw = st.text_input(
                    "Your guess",
                    placeholder=f"Enter a number between {config['low']} and {config['high']}",
                    label_visibility="collapsed",
                    key="guess_input",
                )
                submitted = st.form_submit_button("Submit Guess 🎯", type="primary")

            if submitted:
                if not raw.strip():
                    st.session_state.feedback = (
                        "Invalid input! Please enter a whole number."
                    )
                else:
                    handle_guess(raw)
                st.rerun()

    with right:
        timer_box()
        st.progress(
            min(st.session_state.attempts_used / st.session_state.max_attempts, 1.0),
            text=f"Attempts used: {st.session_state.attempts_used} of {st.session_state.max_attempts}",
        )

        hints_left = logic.HINT_LIMIT - st.session_state.hints_used
        if status == "playing":
            st.markdown(
                f"""
                <div class="card">
                  <div class="card-title">💡 Hint system</div>
                  <div class="card-note">Up to {logic.HINT_LIMIT} hints per round.
                  Finish under {logic.TIME_BONUS_TARGET}s to earn the full time bonus.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.session_state.hint_text:
                st.markdown(
                    f'<div class="hint">{st.session_state.hint_text}</div>',
                    unsafe_allow_html=True,
                )
            if st.button(f"💡 Get Hint ({hints_left} left)", disabled=hints_left <= 0):
                st.session_state.hint_text = logic.get_hint(
                    st.session_state.secret,
                    st.session_state.low,
                    st.session_state.high,
                    st.session_state.hints_used,
                )
                st.session_state.hints_used += 1
                st.rerun()
        elif st.session_state.hint_text:
            st.markdown(
                f'<div class="hint">{st.session_state.hint_text}</div>',
                unsafe_allow_html=True,
            )

        if status == "playing":
            if st.button("🔄 Restart Current Game"):
                start_game(st.session_state.difficulty)
                st.rerun()
            if st.button("🏳️ End Game (Give Up)"):
                finish_round(False)
                st.rerun()
        else:
            if st.button("🔄 Play Again (Same Difficulty)", type="primary"):
                start_game(st.session_state.difficulty)
                st.rerun()

        if st.button("🎚️ Change Difficulty"):
            st.session_state.screen = "difficulty"
            st.rerun()
        if st.button("🏠 New Game (Home)"):
            st.session_state.screen = "welcome"
            st.rerun()

    st.write("")
    render_statistics()

    st.markdown(
        f"<div class='card-note' style='text-align:center;margin-top:2rem;'>"
        f"{COLLEGE} · {COLLEGE_SUB} · {ACTIVITY}</div>",
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main():
    init_state()
    screen = st.session_state.screen

    if screen == "welcome":
        render_welcome()
    elif screen == "difficulty":
        render_difficulty()
    else:
        if st.session_state.start_time is None:
            st.session_state.screen = "welcome"
            st.rerun()
        render_game()


if __name__ == "__main__":
    main()

```

## 🌐 Live Website

🔗 [View Live Portfolio](https://number-guessing-name-kh9ezhtatufw9hx6cy53p9.streamlit.app)

<<<<<<< HEAD
# Number Guessing Game — Python + Streamlit

**SIR ISAAC NEWTON COLLEGE OF ENGINEERING AND TECHNOLOGY**
Pappakovil – Nagapattinam · Skill Development Cell
Problem-Solving Activity 1

An interactive Number Guessing Game built with **Python** and **Streamlit**. The
game rules live in `game_logic.py` (pure Python) and the browser interface lives in
`app.py`.

## Features

- Genuine random secret number for every round (`random.randint`)
- Three difficulty levels: Easy (1–50, 15 attempts), Medium (1–100, 10), Hard (1–200, 8)
- "Too Low" / "Too High" feedback, winning message and attempt counter
- Input validation for text, empty input, zero and out-of-range numbers
- Live timer with a time-based bonus
- Score based on difficulty, remaining attempts and speed
- 3 limited hints per round (even/odd, narrow window, half-range clue)
- Statistics: games played, won, lost, win %, average attempts, best score
- Best scores saved locally in `data/scores.json`
- Replay, restart, change difficulty and reset-statistics (with confirmation)
- Dark gaming UI with gradients, cards and responsive layout

## Requirements

- Python 3.10 or newer
- A modern browser (Chrome, Edge or Firefox)
- Streamlit (installed from `requirements.txt`)

## Run on Windows (CMD)

```bat
cd number_guessing_game
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

The app opens at <http://localhost:8501>. Press `Ctrl + C` in the terminal to stop it.

### Quick run without a virtual environment

```bat
cd number_guessing_game
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## Test the game logic from the terminal

```bat
python game_logic.py
```

This runs the built-in self-test and prints `All logic checks passed.`

## Project structure

```
number_guessing_game/
│
├── app.py                      # Streamlit interface (screens, styling, session state)
├── game_logic.py               # Pure Python game rules (no Streamlit code)
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml             # dark theme
├── data/
│   └── scores.json             # persistent best scores
└── documentation/
    ├── project_report.md       # academic report
    └── screenshots/            # genuine screenshots of the running app
```

## Scoring

```
score = base points × remaining attempts + max(0, 120 − elapsed seconds) × 2
```

| Difficulty | Base points | Attempts | Maximum score |
|---|---|---|---|
| Easy | 10 | 15 | 390 |
| Medium | 20 | 10 | 440 |
| Hard | 30 | 8 | 480 |

## Notes

- The secret number is never hardcoded; `random.randint` runs when each round starts.
- `data/scores.json` is updated only when a score beats the stored record, and it is
  written through a temporary file so the record is not lost on a crash.
- Invalid input (text, empty, 0 or out of range) is rejected without using an attempt.
=======
# number-guessing-name
>>>>>>> origin/main

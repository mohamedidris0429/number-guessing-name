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

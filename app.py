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

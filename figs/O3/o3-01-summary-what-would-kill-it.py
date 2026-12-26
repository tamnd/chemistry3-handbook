"""O3, Chapter 1: summary what would kill it."""

from _o3_01 import LEFT_OVER, MODELS, STRUT, kill, page, tint, way, words

from chb.figlib import FULL, figure


@figure("o3-01-summary-what-would-kill-it", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A card with the title What would kill it, and six questions. 1: What does my model forbid? 2: Can my test fail? 3: "
            "Which other model foretells the same? 4: Does the mark stay quiet? 5: How many errors away is it? 6: Does the way back "
            "use the same pass?")
def summary_what_would_kill_it(c):
    page(c, FULL, 2.6)
    c.rounded_rect(0.6, 0.15, 13.0, 6.45, 0.15, fill="white", color=MODELS["A"], width=1.5)
    c.rounded_rect(0.6, 5.45, 13.0, 6.45, 0.15, fill=tint(MODELS["A"], 0.85), color=MODELS["A"], width=1.5)
    c.text((6.8, 5.95), STRUT + "What would kill it?", color=MODELS["A"], size="large")
    asks = ("What does my model forbid?", "Can my test fail?", "Which other model foretells the same?", "Does the mark stay quiet? Where is the control?", "How many errors away is the result?", "Does the way back use the same pass?")
    for k, t in enumerate(asks):
        y = 4.9 - 0.82 * k
        c.circle((1.35, y), 0.29, fill=tint(LEFT_OVER, 0.86), color=LEFT_OVER, width=1.0)
        words(c, 1.35, y, str(k + 1), LEFT_OVER)
        words(c, 2.0, y, t, pos="right")

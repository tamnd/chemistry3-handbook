"""O3, Chapter 3: problem three splits."""

from _o3_03 import BARRIER, MODEL
from _o3_03_draw import FULL, page, GREY, level, MODELS, words, figure


@figure("o3-03-problem-three-splits", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Three frames with levels, a model, one for each rule. In all of them the real ethane has 0 in the gap form and "
            "12.5 kilojoules per mole on top. The ethane without loans has 64 and 56 by rule A, 30 and 39 by rule B, and 45 "
            "and 48 by rule C.")
def problem_three_splits(c):
    page(c, FULL, 2.9)
    high = lambda v: 1.15 + 0.071 * v
    for k, rule in enumerate("ABC"):
        x = 0.9 + 4.25 * k
        c.rounded_rect(x - 0.6, 0.25, x + 3.45, 6.95, 0.1, color=GREY, width=0.7)
        words(c, x + 1.4, 6.55, "rule " + rule, MODELS[rule])
        for i, (name, real) in enumerate((("gap form", 0), ("on top", BARRIER))):
            z = x - 0.3 + 1.85 * i
            level(c, z, z + 1.5, high(real), over=f"{real:g}", width=2.6)
            level(c, z, z + 1.5, high(MODEL[rule][i]), over=str(MODEL[rule][i]), colour=MODELS[rule], width=1.8, dash="dashed")
            words(c, z + 0.75, 0.6, name, "mutedtext")

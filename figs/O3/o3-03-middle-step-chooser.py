"""O3, Chapter 3: middle step chooser."""

from _o3_03 import BARRIER, MODEL, parts
from _o3_03_draw import FULL, page, level, model, MODELS, words, figure


@figure("o3-03-middle-step-chooser", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Energy levels in two columns, the gap form and on top, a model. The real ethane has 0 and 12.5 kilojoules per "
            "mole, thick lines. The ethane without loans has 64 and 56 by rule A, and 30 and 39 by rule B, dashed lines. By "
            "rule A the push is minus 8 and the lost loan 20.5, by rule B plus 9 and 3.5.")
def middle_step_chooser(c):
    page(c, FULL, 3.0)
    high = lambda v: 0.95 + 0.079 * v
    c.arrow((0.4, 0.7), (0.4, 6.7), color="ink", width=0.9)
    words(c, 0.6, 6.75, "energy, kJ/mol", pos="right")
    for x, name, real, k in ((2.0, "gap form", 0, 0), (7.4, "on top", BARRIER, 1)):
        words(c, x + 1.25, 0.35, name)
        level(c, x, x + 2.5, high(real), colour="ink", width=2.8)
        words(c, x + 2.65, high(real), f"{real:g}", pos="right")
        for rule in "AB":
            v = MODEL[rule][k]
            level(c, x, x + 2.5, high(v), colour=MODELS[rule], width=1.6, dash="dashed")
            words(c, x + 2.65, high(v), f"{rule}: {v}", MODELS[rule], pos="right")
            c.arrow((x + (0.6 if rule == "A" else 1.7), high(v) - 0.06), (x + (0.6 if rule == "A" else 1.7), high(real) + 0.08), color=MODELS[rule], width=0.9)
    words(c, 5.45, high(8), "real", "mutedtext")
    for rule, y in (("A", 5.6), ("B", 3.0)):
        p, l = parts(rule)
        words(c, 10.95, y, "rule " + rule, MODELS[rule], pos="right")
        words(c, 10.95, y - 0.5, "push " + (f"+{p:g}" if p > 0 else f"$-${-p:g}"), pos="right")
        words(c, 10.95, y - 1.0, f"lost loan +{l:g}", pos="right")
        words(c, 10.95, y - 1.5, "sum 12.5", pos="right")
    model(c, 13.35, 6.75)

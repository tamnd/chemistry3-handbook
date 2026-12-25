"""O3, Chapter 5, fig:hid-summary-card. The two laws side by side."""

from _o3 import GREY, MODELS, OUT, STRUT
from _o3_05 import page, pl
from _o3_ideas import card

from chb.figlib import FULL, figure


@figure("o3-05-summary-bend-and-brake", size=(FULL, 2.55), kind="map",
        alt="Two cards. The bend: the law, a rising curve that levels off, the question what is full, and the first milliseconds as the next experiment. The brake: the law, a falling curve, the question what goes home, and another salt as the next experiment.")
def views(c):
    page(c, FULL, 2.55)
    for k, (title, law, ask, ends, then) in enumerate((
            ("the bend", r"$\displaystyle k_\mathrm{obs} = \frac{kK[\mathrm{B}]}{1 + K[\mathrm{B}]}$", "What is full?", "order 1, then 0", "next: the first milliseconds"),
            ("the brake", r"$\displaystyle k_\mathrm{obs} = \frac{k_1}{1 + k_{-1}[\mathrm{X}^{-}]/k_2}$", "What goes home?", "order 0, then $-1$", "next: another salt beside it"))):
        x0 = 0.2 + 6.65 * k
        ink = (MODELS["A"], OUT)[k]
        card(c, x0, 6.2, 6.4, 5.95, title, (), ink)
        c.text((x0 + 3.2, 4.85), law)
        f = pl.Frame(c, (0, 5), (0, 1.1), box=(x0 + 0.55, 1.3, x0 + 3.1, 3.4))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2, grid=False)
        f.curve((lambda x: x / (1 + x)) if k == 0 else (lambda x: 1 / (1 + x)), 0, 5, color=ink, width=1.6)
        f.curve(([0, 5], [1, 1]), color=GREY, width=0.8, dash="dashed")
        c.circle(tuple(f(1, 0.5)), 0.08, fill="white", color=ink, width=1.0)
        c.text((x0 + 1.85, 1.02), r"$[\mathrm{B}]$" if k == 0 else r"$[\mathrm{X}^{-}]$", size="footnotesize")
        c.text((x0 + 3.45, 3.2), STRUT + ask, pos="right", gap=0, color=ink)
        c.text((x0 + 3.45, 2.6), STRUT + "half at " + (r"$1/K$" if k == 0 else r"$k_2/k_{-1}$"), pos="right", gap=0)
        c.text((x0 + 3.45, 2.0), STRUT + ends, pos="right", gap=0, size="footnotesize")
        c.text((x0 + 3.2, 0.58), STRUT + then, color="mutedtext")

"""O3, Chapter 8, fig:kie-summary. All kinds of effects of the chapter on one line of factors."""

from _o3_08 import FULL, HEAVY, IN, LIGHT, OUT, factor_line, figure, page, say, tint
ROWS = [("H through the hill as well", 6.9, 16, HEAVY), ("bond to H breaks on the pass", 2, 6.9, HEAVY), ("bent way", 2.5, 3.5, HEAVY),
        ("heavy water, protons on the pass", 1.4, 3.9, IN), ("a watcher, it opens", 1.1, 1.25, OUT), ("carbon-13, bond breaks or forms", 1.02, 1.05, LIGHT),
        ("a watcher, it closes", 0.8, 0.9, OUT), ("heavy water, fast balance first", 0.333, 0.5, IN)]


@figure("o3-08-summary-scale-of-effects", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A line of factors from 0.3 to 16 with one bar for each kind of effect. Tunnelling lies above 6.9, a bond to H that breaks from 2 to 6.9, "
            "a bent way at 2.5 to 3.5, protons of heavy water at 1.4 to 3.9, watchers at 1.1 to 1.25 and 0.8 to 0.9, carbon-13 near 1.")
def summary(c):
    page(c, FULL, 2.95)
    y0 = 1.0
    at = factor_line(c, 5.5, 13.2, y0, 0.3, 17, [0.3, 0.5, 1, 2, 4, 7, 16])
    c.segment((at(1), y0), (at(1), 7.2), color="ink", width=1.0, dash="dashed")
    for k, (t, a, b, ink) in enumerate(ROWS):
        y = 6.85 - 0.72 * k
        say(c, 5.2, y, t, pos="left")
        c.polygon([(at(a), y - 0.16), (at(b), y - 0.16), (at(b), y + 0.16), (at(a), y + 0.16)], fill=tint(ink, 0.45), color=ink, width=0.8)
    say(c, at(1) - 0.25, 0.1, "D faster", "mutedtext", "left")
    say(c, at(1) + 0.25, 0.1, "H faster", "mutedtext", "right")

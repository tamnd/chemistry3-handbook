"""F6, Chapter 6, fig:atw-answer-table. The seven factors f with which a wrong heat still gives a perfect product."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, box, dot, figure, math, page, say, tint


SEVEN = (("1/2", 2.0), ("2/3", 1.5), ("3/4", 4 / 3), ("1", 1.0), ("4/3", 0.75), ("3/2", 2 / 3), ("2", 0.5))
COBALT, TELLURIUM = 1.49, 1.89
HIDDEN = 6 * 2 * math.log(1.02) / math.log(4)                     # five whole bands, two halves at the ends
assert 0.16 < HIDDEN < 0.18 and abs(COBALT / 1.5 - 1) < 0.02 and 0.05 < 1 - TELLURIUM / 2 < 0.06


@figure("f6-06-answer-table", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A scale for the factor f from 0.5 to 2, with equal lengths for equal percents. Seven narrow bands stand at 0.5, 0.67, "
            "0.75, 1, 1.33, 1.5 and 2, and over each the fraction that the weight gets: 2, 3/2, 4/3, 1, 3/4, 2/3 and 1/2. Cobalt "
            "stands at 1.49 inside the band of 2/3, tellurium at 1.89, a little before the band of 1/2.")
def answer_table(c):
    page(c, FULL, 2.3)
    X = lambda f: 6.73 + 5.9 * math.log(f) / math.log(2)
    for words, f in SEVEN:
        lo, hi = max(f / 1.02, 0.5), min(f * 1.02, 2)
        box(c, X(lo), 1.6, X(hi), 4.1, tint(SOURCE, 0.45), None)
        say(c, X(f), 4.45, rf"\textbf{{{words}}}", color=SOURCE, size="normalsize")
        say(c, X(f), 1.2, f"{f:.2f}".rstrip("0").rstrip("."), color=INK)
        assert abs(f * eval(words) - 1) < 1e-9
    c.segment((X(0.5), 1.6), (X(2), 1.6), color=GREY, width=1.3)
    for name, f, at in (("cobalt", COBALT, 0.35), ("tellurium", TELLURIUM, -0.25)):
        y = 2.45 if name == "cobalt" else 3.5
        dot(c, X(f), y, "slip", r=0.12)
        say(c, X(f) + at, y + 0.2, [name, f"{f:.2f}"], pos="right" if at > 0 else "left", color=SLIP)
    say(c, 6.73, 5.2, "the weight that the law picks, times the true one", color=GREY)
    say(c, 6.73, 0.5, "f, the measured heat divided by the true one", color=GREY)

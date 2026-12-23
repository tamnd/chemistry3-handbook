"""Q1, Chapter 9, fig:nud-check-softer. For a check: two atoms with their gap and their coupling area."""

from _q1_09 import GREY, INK, NEAR, SQUARE, TOTAL, level, page, text, tint

from chb.figlib import figure

H = 2.6
A, B = (10, 50), (5, 100)                                          # the gap in eV and the coupling area in pm
assert (B[1] ** 2 / B[0]) / (A[1] ** 2 / A[0]) == 8


@figure("q1-09-check-softer", size=(NEAR, H), kind="energy-profile",
        alt="Two atoms. Atom A has two levels with a gap of 10 eV and a small cloud with a length of 50 pm beside it. Atom B has two levels with a gap of 5 eV and a cloud with a length of 100 pm.")
def softer(c):
    page(c, NEAR, H)
    for x0, (gap, size), name in ((0.4, A, "A"), (6.6, B, "B")):
        y1 = 1.35 + 0.4 * gap
        level(c, x0, x0 + 1.9, 1.35, TOTAL, 2.2)
        level(c, x0, x0 + 1.9, y1, GREY, 2.0)
        c.path([(x0 + 0.5, 1.41), (x0 + 0.5, y1 - 0.06)], color=INK, width=0.9, arrow="<->")
        text(c, x0 + 0.6, (1.35 + y1) / 2, f"{gap} eV", INK, "right", gap=1)
        r = 0.0125 * size
        x = x0 + 3.9
        for k in range(6):
            c.circle((x, 3.35), r * (1 - k / 6), n=60, color=None, fill=tint(SQUARE, 0.88 - 0.1 * k))
        c.circle((x, 3.35), 0.06, n=20, color=None, fill=INK)
        c.path([(x, 1.75), (x + r, 1.75)], color=INK, width=0.9, arrow="<->")
        for q in (x, x + r):
            c.segment((q, 1.62), (q, 3.3 if q > x else 3.25), color=GREY, width=0.5, dash="dotted")
        text(c, x + r / 2, 1.6, f"{size} pm", INK, "below", gap=1)
        text(c, x0 + 2.6, 0.45, f"atom {name}", INK)

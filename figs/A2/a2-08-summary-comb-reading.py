"""A2, Chapter 8, fig:cpl-summary. The question before all others, and the four questions to one comb."""

from _a2_08 import BIG, FULL, GREY, PROTON, STRUT, bars, dividers, figure, page, projection, span

FOUR = (("how many?", "$n + 1$ lines,", "$n$ next door"), ("how wide?", "the step in hertz,", "on each magnet"), ("who else has it?", "the partner has", "the same step"),
        ("which angle?", "180° large,", "60° small"))


@figure("a2-08-summary-comb-reading", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Above, a wide field: may you count, is the distance of the partners at least ten times the step? Below, four fields with small pictures: how many, how wide, who else has it, and "
            "which angle.")
def summary(c):
    page(c, FULL, 3.2)
    c.rounded_rect(0.1, 6.45, 13.36, 8.0, 0.15, color="#B45309", width=1.4, fill="white")
    c.text((6.73, 7.55), STRUT + "First: may you count?")
    c.text((6.73, 6.95), STRUT + r"The partners are at least ten steps apart in hertz: $\Delta\nu > 10\,J$.", color="mutedtext")
    for k, (title, one, two) in enumerate(FOUR):
        x0 = 0.1 + 3.36 * k
        x = x0 + 1.59
        c.arrow((x, 6.35), (x, 5.75), color=GREY, width=1.1)
        c.rounded_rect(x0, 0.1, x0 + 3.18, 5.65, 0.15, color=GREY, width=0.9, fill="white")
        c.text((x, 5.25), STRUT + title, color=PROTON)
        c.text((x, 1.05), STRUT + one, size="small")
        c.text((x, 0.6), STRUT + two, size="small")
        if k == 3:
            projection(c, x, 3.05, 0.5, 180)
            continue
        c.segment((x - 1.3, 1.75), (x + 1.3, 1.75), color="ink", width=0.7)
        if k == 0:
            bars(c, x - 0.78, 0.52, 1.75, (1, 3, 3, 1), 2.3, PROTON, 2.8)
            for i in range(4):
                c.text((x - 0.78 + 0.52 * i, (2.7, 4.3, 4.3, 2.7)[i]), STRUT + str(i + 1), size="small")
        elif k == 1:
            bars(c, x - 0.78, 0.52, 1.75, (1, 3, 3, 1), 1.5, PROTON, 2.8)
            dividers(c, x - 0.26, x + 0.26, 3.35, 0.95)
        else:
            bars(c, x - 1.05, 0.3, 1.75, (1, 3, 3, 1), 1.6, PROTON, 2.4)
            bars(c, x + 0.45, 0.3, 1.75, (1, 2, 1), 1.9, PROTON, 2.4)
            span(c, x - 0.6, x + 0.75, 3.95, "the same", BIG, gap=1)

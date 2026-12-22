"""P2, Chapter 9, fig:buf-four-liquids. Where one millimole of strong acid or strong base sends the pH of four liquids."""

from _p2_09 import ACID, BASE, ethanoate, ph_of

from chb.figlib import FULL, figure, tint

ROWS = (("water", ph_of(0, []), ph_of(-1 / 101, []), ph_of(1 / 101, [])),
        ("10 mmol ethanoic acid", ethanoate(10, 0), ethanoate(10, 0, -1, 101), ethanoate(10, 0, 1, 101)),
        ("10 mmol ethanoate", ethanoate(0, 10), ethanoate(0, 10, -1, 101), ethanoate(0, 10, 1, 101)),
        ("10 mmol of each", ethanoate(10, 10), ethanoate(10, 10, -1, 101), ethanoate(10, 10, 1, 101)))
assert [[round(v, 2) for v in r[1:]] for r in ROWS] == [
    [7.00, 2.00, 12.00], [2.88, 2.00, 3.81], [8.88, 5.71, 12.00], [4.76, 4.67, 4.85]]
S = 1.25                                               # units of the drawing for one step of pH


@figure("p2-09-four-liquids", size=(FULL, 2.2), kind="graph",
        alt="Four rows on one axis of the pH from 1 to 13. A dot is the start, and an arrow goes to the pH after 1 mmol of strong acid and "
            "another to the pH after 1 mmol of strong base. Water goes from 7 to 2 and to 12. Ethanoic acid goes from 2.88 to 2.00 and 3.81. "
            "Ethanoate goes from 8.88 to 5.71 and 12.00. The mixture of both stays between 4.67 and 4.85.")
def four_liquids(c):
    for v in range(1, 14):
        c.segment((S * v, 0.6), (S * v, 6.9), color="light", width=0.6)
        c.text((S * v, 0.25), f"{v}", pos="center")
    c.label((S * 13 + 0.5, 0.25), "\\mathrm{pH}", pos="right", gap=0)
    for k, (name, start, acid, base) in enumerate(ROWS):
        y = 6.2 - 1.55 * k
        c.text((0.6, y), name, pos="left", gap=0)
        for end, col in ((acid, ACID), (base, BASE)):
            if abs(end - start) > 0.5:
                c.segment((S * start, y), (S * end, y), color=col, width=2.6, arrow="->")
            else:
                c.segment((S * start, y), (S * end, y), color=col, width=9.0)
        c.point((S * start, y), color="ink", r=3.0 if k < 3 else 1.1)   # a full dot would hide the two short bars
    c.text((S * 4.5, 6.6), "with acid", color=ACID, pos="center")
    c.text((S * 9.5, 6.6), "with base", color=BASE, pos="center")
    c.view(-5.3, 17.6, -0.1, 7.0)

"""O1, Chapter 5, fig:trn-check-pentane. The curve of the middle bond of a chain, with four marked points."""

from _o1_05 import BOTH, COLD, GAUCHE, TOP, butane_prices, page, turn_axes

from chb.figlib import WIDE, figure

H = 2.35
MARKS = {"A": 0, "B": 60, "C": 120, "D": 180}
assert [round(float(butane_prices(a)), 1) for a in MARKS.values()] == [BOTH, GAUCHE, TOP, 0]


@figure("o1-05-check-pentane-stops", size=(WIDE, H), aspect="auto", kind="energy-profile",
        alt="Half of the curve of butane, from 0 to 180 degrees. Four points are marked: A on the highest hill at 0 degrees, B in "
            "the shallow valley at 60 degrees, C on the lower hill at 120 degrees and D in the deep valley at 180 degrees.")
def check_pentane(c):
    page(c, WIDE, H)
    f = turn_axes(c, (1.6, 1.35, 9.6, 5.2), 20, (0, 5, 10, 15, 20), half=True)
    f.curve(butane_prices, color=COLD)
    for name, a in MARKS.items():
        p = f(a, butane_prices(a))
        c.point(p, color="ink", r=3)
        c.text(p + (0.32, 0.27 if a else -0.05), rf"\textbf{{{name}}}")

"""Q1, Chapter 5, fig:hat-levels-of-hydrogen. The levels 1 to 4 in columns for s, p and d, with the number of states at each line."""

from _q1_05 import INK, MOST, RY, TOTAL, frame, page, text, tint, upright

from chb.figlib import FILL, figure

H = 3.1


@figure("q1-05-levels-of-hydrogen", size=(MOST, H), kind="graph",
        alt="An energy axis from minus 14 to 0 electronvolts with three columns. In column s are lines at minus 13.61, 3.40, 1.51 and 0.85, each with 1 state. In column p the lines begin at minus 3.40, each with 3 states. In column d they "
            "begin at minus 1.51, each with 5 states. Lines of one row have the same height.")
def levels(c):
    page(c, MOST, H)
    f = frame(c, (0, 10), (-14, 0.9), (1.1, 0.5, 10.4, 6.9))
    upright(c, f, (-14, -12, -10, -8, -6, -4, -2, 0), grid=False)
    c.path([f(0, 0), f(10, 0), f(10, 0.9), f(0, 0.9)], closed=True, color=None, fill=tint(TOTAL, 0.86), layer=FILL)
    text(c, *f(5, 0.45), "free: every energy", INK)
    for l, name in enumerate("spd"):
        x = 1.0 + 3.0 * l
        for n in range(l + 1, 5):
            e = -RY / n ** 2
            c.segment(f(x, e), f(x + 2.1, e), color=TOTAL, width=1.7)
            text(c, *f(x + 2.1, e), str(2 * l + 1), INK, "right", gap=3)
            if l == 0 and n < 4:
                text(c, *f(x + 1.0, e), rf"{n}s: ${e:.2f}$ eV", INK, "below", gap=3)
        text(c, *f(x + 1.0, -RY / (l + 1) ** 2 - (1.6 if l < 1 else 1.1)), "", INK)
        if l:
            text(c, *f(x + 1.0, -RY / (l + 1) ** 2), f"{l + 1}{name}", INK, "below", gap=3)
    for n in (1, 2, 3, 4):
        text(c, *f(10, -RY / n ** 2), f"$n = {n}$" if n < 4 else "", INK, "right", gap=2)
    text(c, *f(6.4, -9.2), "Under these lines there is no", INK)
    text(c, *f(6.4, -10.1), "p state and no d state.", INK)
